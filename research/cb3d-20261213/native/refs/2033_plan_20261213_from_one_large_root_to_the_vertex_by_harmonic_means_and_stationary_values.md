# The remaining small end after the two-phase large-root test

This is an active plan, not a proof. See 2032 and 2028. Use the latter's definitions and all the estimates in its appendix (independent earlier proof 2019). Need a separate verification of new estimates before using them.

For small point sources with algebraic patch, assume the single large root theorem. Then \(n=\gamma=2m+1\), \(m\ge2\), \(F=r^n+\sum r^p B_{ph}(z)\), top harmonic \(H=B_{0m}\). At \(z=x r^2 v+x^{-1}u\), \(r=r_\infty(v,u,x)=-x^m H(v)+O(x^{m-1})\). This branch is holomorphic for large x, locally uniform at \(H(v)\ne0\), by the implicit function theorem. There is a sharp directional question about the null sum
\[
           A(p,x)=\sum x^\ell H_\ell(V(p)),\quad V(a,b)=(a^2-b^2,i(a^2+b^2),2ab).
\]
At a generic spinor \(p\), \(v=V(p)\), the conjectured leading expression on positive rays is
\[
 -p_c r_\infty\exp\{ik d\cdot(x r_\infty^2 v+x^{-1}u)\},\qquad
           \Re(ik x^\gamma P(v))\gtrsim |x|^\gamma,\quad
           P(v)=(d\cdot v)H(v)^2.
\]
Use analytic \(u(p)\) or any bounded local complements for the estimate. Varying the complement changes the exponent by \(O(1/x)\). The negative sign uses the conjugated incident phase and \(-ik\).

## Local estimate

At \(R=|x|\) let \(W(p)\) be \(R^m\) times the exponential of
\[
 \max(\Re\Phi(p,x),\epsilon R^\gamma)+C|p-p_0|^2 R^\gamma
\]
with \(\Phi\) the **actual** large-branch exponent, \(C\) chosen large so the edge of a fixed compact spinor disk exceeds the global bound. The latter follows from the BT coefficient bound and its reverse evaluation estimate: \(|H_\ell(V(p))|\le(C'/\ell^{1/\gamma})^\ell\) on fixed compact sets. Split into bands \(N=\lfloor c R^\gamma\rfloor\) and \(L=\lceil C_* R^\gamma\rceil\), with c sufficiently small relative to the cutoff and \(C_*\) sufficiently large. Use the supremum of
\[
       s^{-N}|A_{[N,L]}(p,sx)|/W(p),\quad 0<s\le1.
\]
At very small s that quantity is negligible directly from the coefficients (choose \(s_0\) first with \(s_0^\gamma\ll\epsilon\), use \(s_0^{-N}\) by the maximum principle on the smaller disk; then take c small). At larger s use the actual equality at the outer root and compute the errors by the ray multipliers of 2016 and the angular Cauchy estimate of 2019 on the spinor circle of radius \(\delta j/R^\gamma\). The weight costs \(e^{C'j}\), so the remaining angular power cost is \((C''/(R j))^j\). The real exponent at \(sx\) has monotone radial growth of order \(R^\gamma\) when near the cutoff from above, dominating \(s^{-N}\); if close to zero the cutoff absorbs it. This should imply uniform boundedness by \(C W\), and relative asymptotics in all closed subsectors of strict positivity. Need in addition a cutoff upper estimate near \(H(v)=0\), via maximum principle in the spinor. At \(d\cdot v=0\) the large root is still analytic unless \(H=0\). In using contour deformations, only a finite number of fixed compact subcharts should be necessary.

## Small-radius constraint

For \(\omega=V(p)+V(q)\) with \(Q(\omega)=1\), the angular circle average of \(H_\ell(V(p\cos\theta+q\sin\theta))\) is \(b_\ell H_\ell(\omega)\), \(b_\ell=4^{-\ell}\binom{2\ell}{\ell}\), by the determinant identity for powers of null forms. Hence \(r\) times the scattered field at \(z=t\omega,r=t\) is this circle average of the null sum with multiplier \(Z_\ell(kt)/b_\ell\), at \(x=1/t\). The beta identity
\[
     1/b_\ell=(\ell+1/2)\int_0^1 u^\ell(1-u)^{-1/2}\,du
\]
should give a factor \(\sqrt{\pi\gamma\Phi}\) on the growing rays by Laplace localization and differentiated analytic estimates. Here \(Z_\ell(kt)\) is negligible as a perturbation. On every lifted root \(F(t\omega,t)=0\), the resulting integral has to be \(O(t)\) for bounded \(\omega\) as \(t\to0\). The limiting angular curve is
\[
                 f_0(\omega)=\sum_{p+h=m}B_{ph}(\omega)=0
\]
on the unit quadric; allow Puiseux deformations in t. A unique nondegenerate saddle reaching the positive real maximum on an admissible contour is impossible. Two separated simple saddles must have equal leading values, equal polar parts of the full stationary phases (use a small perturbation of the chosen argument to detect any nonzero difference), and their prefactors after removing exponentials must have equal squares. The last statement uses BOTH physical signs, choosing independent maximizing rays, since each constant exponential in the quotient is reversed. Justify use of matching Puiseux branches, uniform Laplace estimates and dominance.

## Geometry of a tie

In a projective spinor coordinate \(s\) let \(v(s)=V(1,s),\ A(s)=d\cdot v(s),\ g(s)=(A(s)H(v(s))^2)^{1/\gamma}\) with local root choices. At fixed \(\omega\) the leading phase up to scalar is \((g(s)/D(s))^\gamma\), \(D(s)=v(s)\cdot\omega\). The angular measure has \(d\theta/ds=\mathrm{const}/D(s)\). At distinct stationary points \(s,t\) with nonzero equal value choose the local roots so a quadratic \(Q_0\) proportional to \(D\) has simultaneous first-order tangencies with g. Thus
\[
         2(g(t)-g(s))=(t-s)(g'(s)+g'(t)).
\]
The squared amplitude comparison above should imply
\[
         A(s)(g''(s)-Q_0'')=A(t)(g''(t)-Q_0'').
\]
Indeed the incident prefactor square is proportional to \(D/A\) at equal phase, and the angular second derivative is proportional to \(D(g''-Q_0'')\). Differentiating the first relation along a curve of tied pairs gives \(ds/A(s)+dt/A(t)=0\). In a polar frame of the prescribed d, \(A(s)=2s\), so \(st\) is constant. For nonconstant s this imposes a reflection law on g up to a quadratic summand. Check that law algebraically; irrationality should remove the summand, leaving a meridian plane for the angular locus, or a special axial factor. Analyse later powers of t for such planes.

## Finding the saddles

Approach infinity on \(f_0=0\) near a projective zero of H of multiplicity \(\mu\), with local transverse spinor displacement \(\tau\), and use \(\omega=\epsilon^{-1}V(p(\tau))+\epsilon V(q(\tau))\) normalized to unit bilinear square. With \(\epsilon\to0\), if \(|\tau|\gg|\epsilon|\) the angular phase after normalization is essentially \(\cos^{2\gamma}\theta\). Otherwise limiting phases are
\[
      \cos^{2\gamma-j}\theta\ (C\cos\theta+D'\sin\theta)^j,\qquad
       j=2\mu+\mathbf1_{\{A=0\}},
\]
with \(D'\ne0\). Write \(y=e^{2i\theta}\). This is a constant times \((y+1)^{2\gamma-j}(\alpha y+\beta)^j/y^\gamma\). Optimize the circle radius to minimize the modulus maximum. For generic coefficients the logarithm as a function of \((\cos\arg y,\sin\arg y)\) is concave on the disk, with a unique maximizing point unless the two affine directions are opposite. There are at most two nontrivial critical points. Need to handle collinear, double stationary and exceptional axial cases, not just generic directions. This approach concerns the isolated-centre problem; it gives no reduction to that case for arbitrary smooth bodies.

