# Longitudinal growth required of an entire line density radiating a true single-plane obstacle

## Statement

Take the prescribed \(k>0,d\in S^2\) and coefficient-one plane. Let an outgoing potential be generated on the segment \(c+td,\ -f\le t\le f\), \(f>0\), by the physical-space density \(g(t)\,dt\), where \(g\) is any complex entire function of finite exponential type. There is no restriction on its growth on the real line and no assumption that it is the Fourier transform of a distribution on the real axis. If its full complex far field is the actual scattered far field of an original smooth CB obstacle, the entire wall is a prolate spheroid with those two foci. There is at most one such obstacle among all original competitors, without any geometry or topology restrictions.

Write \(a>1\) for that wall's prolate radial coordinate (major semiaxis \(fa\)), and define the lower imaginary strip growth
\[
 T_-=\limsup_{\tau\to\infty}\frac1{\tau}
      \log\!\left(\max_{|x|\le f}|g(x-i\tau)|\right).
\]
Then necessarily
\[
                         T_-\ \ge\ k(2a^2-1).                         \tag{1}
\]
In particular no density of exponential type at most \(k\), including any polynomial, realizes even one obstacle. If \(g(t)=\langle m(\mu),e^{ik\mu t}\rangle\) for a nonzero compactly supported distribution \(m\) of any finite order on the real axis, (1) forces \(\max\operatorname{supp}m\ge 2a^2-1\). Distributions supported entirely on physically propagating longitudinal frequencies \([-1,1]\) are excluded at every order. This is a constraint on an equivalent source for the *original* measured single plane. It does not assume actual acoustic sources on the line in the experiment. The unrestricted CB conjecture is open.

## Proof

Use \(\xi>1\) and \(-1\le\eta\le1\) outside the segment, \(z=(x-c)\cdot d=f\xi\eta\), \(\rho^2=f^2(\xi^2-1)(1-\eta^2)\), and \(q=kf\). Put \(p_0=e^{ikd\cdot c}\). The change of physical integration variable to \(s\in[-1,1]\) is
\[
 h=(\xi^2-1+s^2)^{1/2},\quad t=f[s+(\xi-h)\eta],\quad
 |x-c-td|=f(h-s\eta),\qquad dt/|x-c-td|=ds/h.
\]
Squaring verifies the distance identity and \(dt/ds=f(1-s\eta/h)>0\). Thus the true potential has the continuation
\[
    4\pi v(\xi,\eta)=
       \int_{-1}^1 e^{iq(h-s\eta)}
             g\!\left(f[s+(\xi-h)\eta]\right)\frac{ds}{h}.             \tag{2}
\]
For real \(s\) use the branch holomorphic on \(D=\{\Re\xi>1\}\) that is positive at large real \(\xi\). The right side is holomorphic on \(D\times\mathbb C\), and on compact base sets has angular exponential type uniformly bounded, since for any number \(T\) greater than the type of \(g\) one has \(|g(w)|\le C_T e^{T|w|}\). The same conclusions apply to reflection \(v^\#(\xi,\eta)=\overline{v(\bar\xi,\bar\eta)}\).

**A contour establishing the required global bound at real radial infinity.** The original bandlimited-density argument used a real Fourier parameter to do this. Here no such parameter is available. Take \(\eta=X+iY\). For large real \(\xi\), deform the \(s\)-interval to
\[
                  s=u-i\,\mathrm{sgn}(X)\,\delta(1-u^2),
                       \qquad -1\le u\le1,
\]
with any fixed \(0<\delta<1/4\) (use the real interval when \(X=0\)). The deformation stays in a fixed bounded simply connected complex neighborhood of the real segment on which \(h\) has a single branch for all sufficiently large \(\xi\). All integrands are holomorphic there and the endpoints are fixed. Uniformly on these contours,
\[
 |h|^{-1}\le C/\xi,\quad |\Im h|\le C/\xi,\quad
 |\xi-h|=\frac{|1-s^2|}{|\xi+h|}\le C(1-u^2)/\xi .
\]
The last bound follows by factoring \(1-s^2=(1-s)(1+s)\) and the explicit graph. Thus the integrand after parametrization, in modulus, is at most
\[
 \frac C{\xi}
   \exp\left(q|Y|-q\delta(1-u^2)|X|+
               (C/\xi)(1-u^2)(|X|+|Y|)\right).
\]
Here the sign of the imaginary shift is chosen to damp \(X\), since
\(\Re[-iqs\eta]=q(uY+\Im(s)X)\). The bound on \(g\) was applied at its full complex argument, with the bounded term \(fs\) absorbed into \(C\). For all sufficiently large \(\xi\), the \(|X|\) contribution is nonpositive. Hence
\[
       |v(\xi,\eta)|+|v^\#(\xi,\eta)|
                  \le C\xi^{-1}\exp\big((q+C/\xi)|Y|\big)             \tag{3}
\]
at every complex \(\eta\). One of \(p_0e^{iq\xi\eta}\) and its reflection has modulus \(e^{q\xi|Y|}\). From (3) \(U=p_0e^{iq\xi\eta}+v\) and \(U^\#\) have no common angular root for any sufficiently large real \(\xi\), and \(U(\xi,0)\ne0\) there.

**Effect on a full physical wall.** We recall the finite-growth divisor argument, with the detailed current estimate in [the verified continuous line-source proof](line-spectrum-rigidity.md). Remove from \(D\) the discrete zeros of \(U(\xi,0)\). On the remaining connected base take the reduced one-dimensional part \(X_0\) of the common analytic zeros of \(U,U^\#\); it has no vertical fiber. On compact base sets, angular root counts in disks of radius \(R\) are \(O(R)\) by Jensen. The area estimate on \(X_0\) with metric \(i\,d\xi\wedge d\bar\xi+R^{-2}i\,d\eta\wedge d\bar\eta\), integrated over the compact base and \(|\eta|\le2R\), is \(O(R)\). Indeed rescale \(\eta=Rw\), bound the local \(L^1\) norm of \(\log|U|\) by \(O(R)\) using the exponential upper bound, Jensen's lower circular mean at \(w=0\), and the uniformly nonzero value there; pair the Poincaré–Lelong formula with a compact cutoff. The curve current is dominated by this divisor. For each integer \(l\ge2\), the fiber sum of \(\eta^{-l}\) over \(X_0\), counted with projection multiplicities, is holomorphic in the base. The tails on each compact are \(O(R^{1-l})\) by the root count. To check extension through escaping roots, push forward \(\eta^{-l}\) times a cutoff on \(|\eta|\le2R\), equal to one up to \(R\); Stokes and Cauchy–Schwarz bound its distributional antiholomorphic derivative on a fixed compact test by \(O(R^{-l-1}R^{1/2}R^{3/2})\) using the area estimate. The fiber sums vanish everywhere by (3) and the identity theorem. The meromorphic generating sum \(\sum_\eta\eta^{-2}(1-s/\eta)^{-1}\) on any fixed fiber consequently has zero Taylor series at the origin, ruling out every pole of positive multiplicity there. Hence no one-dimensional common-zero component persists. The isolated zeros and earlier excluded base values project to a countable subset of the real radial interval.

If an original obstacle realizes the potential, its scattered wave equals (2) throughout its connected own fluid with the segment removed, by Rellich and continuation: a path in a real open three-dimensional fluid can be perturbed off a segment. The physical trace therefore gives a common root on every real wall point off the segment. The continuous prolate radius on the connected full wall thus ranges over a countable subset, including \(\xi=1\) on the segment; it must be constant, equal to some \(a>1\). A compact embedded boundary contained in the connected spheroid at \(a\) equals it by invariance of domain. Two distinct such leaves cannot simultaneously be sound-soft for this unit plane: project the true \(U\) between them onto the regular angular eigenbasis of \(-\partial_\eta[(1-\eta^2)\partial_\eta]+q^2\eta^2\). Its eigenvalues tend to infinity. With both radial endpoints zero, integration of the radial equation forces every mode of separation eigenvalue greater than \(q^2\) times the square of the outer radius coordinate to vanish. Those radial coefficients then vanish throughout \(\xi>1\) by ODE continuation. On real \(\eta\in[-1,1]\) at real \(\xi\to\infty\), the scattered layer tends uniformly to zero since \(g\) is bounded on the physical segment, while \(p_0e^{iq\xi\eta}\) tends weakly to zero with constant nonzero \(L^2\)-norm. The alleged fixed finite-dimensional angular span is impossible. This proves uniqueness against arbitrary original competitors for this class of data.

**Growth visible on the actual spheroid.** The complete zero trace implies \(U(a,\eta)=0\) for every complex \(\eta\) by the identity theorem in (2). If \(T_-<k(2a^2-1)\), select a real \(T\ge0\) strictly between \(\max(0,T_-)\) and \(k(2a^2-1)\). The definition and compactness for bounded \(\tau\) give \(|g(x-i\tau)|\le C e^{T\tau}\) for all \(|x|\le f,\tau\ge0\). Put \(\eta=-iY,\ Y>0\) in (2) without deforming the real \(s\)-interval. Now \(\xi-h=a-h\ge0\). The maximum real exponential growth rate of the integral per \(qY\) is bounded by
\[
  M_a(b)=\max_{-1\le s\le1}\{-s+b(a-\sqrt{a^2-1+s^2})\},\qquad b=T/k.
\]
For \(0\le b\le a\) the maximum equals 1 at \(s=-1\). For \(b>a\) the maximum occurs at \(s=-\sqrt{(a^2-1)/(b^2-1)}\), and equals \(ab-\sqrt{(a^2-1)(b^2-1)}\). This second expression is strictly increasing for \(b>a\) and equals \(a\) at \(b=2a^2-1\). Our strict inequality thus gives \(|v(a,-iY)|\le C e^{qY M_a(b)}=o(e^{qaY})\), impossible since it must cancel \(p_0e^{qaY}\). This proves (1). For a compact real angular distribution, the finite-order estimate after cutting off on any neighborhood of its support yields a polynomial in \(\tau\) times \(\exp(k\tau(\max\operatorname{supp}m+\varepsilon))\) uniformly on the indicated strip. Sending \(\varepsilon\downarrow0\) proves the last assertion.
