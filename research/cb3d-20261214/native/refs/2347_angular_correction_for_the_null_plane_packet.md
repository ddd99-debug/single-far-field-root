# The angular correction when passing from the null-plane packet to centered balls

## Statement

This note compares two descriptions of the **same** physical energy. The interval packet in Proposition 311 and the missing-interior identity in Proposition 312 are prior results. Here we compute the angular derivative term in the conversion between those packets and the centered spatial renormalization used in R2341. This checks exactly what information one may try to recover by combining these routes.

Let \(\Gamma\) be a smooth compact closed surface, \(q\) a smooth complex density, \(k>0\) and \(d\) a unit vector. Set
\[
 \psi(x)=-\int_\Gamma \frac{e^{ik|x-y|}}{4\pi|x-y|}\,q(y)\,dS_y,\qquad
 F(\theta)=-\int_\Gamma e^{-ik\theta\cdot y}q(y)\,dS_y.
\]
Use real \(a(\theta)\) bounded and continuous, with \(a(\theta)\le\min_{y\in\Gamma}(d-\theta)\cdot y\), and write
\[
 B(t,\theta)=-\int_\Gamma e^{it(d-\theta)\cdot y-ikd\cdot y}q(y)\,dS_y,\qquad
 Z(t,\theta)=\frac{t B(t,\theta)-k e^{i(t-k)a(\theta)} F(\theta)}{t-k}.
\]
Use \(dt\,d\theta/(16\pi^3)\) for the squared norm on real frequencies and directions. Put \(P=(\nabla-ikd)\psi\), \(g=1-d\cdot\theta\), \(d_T=d-(d\cdot\theta)\theta\). Then
\[
 \begin{split}
 C&=\lim_{R\to\infty}\left(\int_{|x|<R}|P|^2-
                R\frac{k^2}{8\pi^2}\int_{S^2}g|F|^2\right),\\
 \|Z\|^2&=C-\frac{k}{8\pi^2}\int_{S^2}d_T\cdot\Im(\bar F\nabla_{S^2} F)
             -\frac{k^2}{8\pi^2}\int_{S^2}a|F|^2 .                    \tag{1}
 \end{split}
\]
The limit in the first line exists. Both sides use only the given density at one frequency.

For the physical total conormal, \(\psi=s\) outside and \(\psi=-p\) inside, hence \(C=C_D\) in the intrinsic travel test. At equal full far fields, using a common cutoff, the two corrections in (1) are identical. Thus the **difference** of the two interval energies cannot supply a different sign from the difference of the individual centered energies. This last observation does not use nesting.

## Proof

### A frozen modulated source

Use \(\zeta=k+i\epsilon\) with \(\epsilon>0\). Replace the frequency of the kernel by \(\zeta\) and its density by \(e^{i(\zeta-k)d\cdot y}q(y)\). Denote the resulting field by \(\psi_\zeta\). This is a mathematical modulation of a known density. Write \(\eta_\zeta=e^{-i\zeta d\cdot x}\psi_\zeta\). It satisfies
\[
 (\Delta+2i\zeta\partial_d)\eta_\zeta=e^{-ikd\cdot y}q\,dS_\Gamma.
\]
It has finite gradient energy and belongs to \(L^6(\mathbb R^3)\). Locally these assertions are the ordinary layer estimates for a smooth density on a smooth wall. At large radius its size is \(O(e^{-\epsilon r g}/r)\), and its gradient is \(O(e^{-\epsilon r g}(\sqrt g/r+1/r^2))\), which is square integrable since \(d\theta\) on functions of \(g\) is \(2\pi\,dg\). All estimates for the kernel expansions before the factor \(e^{-\epsilon r g}\) are uniform for small \(\epsilon\).

With the Fourier convention \(e^{-ix\cdot\xi}\), use \(\xi=t(\theta-d)\). This is one-to-one off a null set with \(t=-|\xi|^2/(2d\cdot\xi)\), Jacobian \(t^2g\) and \(|\xi|^2=2t^2g\). Off zero the Fourier equation gives
\(
 \widehat{\eta_\zeta}=t B(t,\theta)/(|\xi|^2(t-\zeta)).
\)
Consequently
\[
 \int_{\mathbb R^3}|\nabla\eta_\zeta|^2
  =\frac1{16\pi^3}\int\frac{t^2|B(t,\theta)|^2}{(t-k)^2+\epsilon^2}\,dt\,d\theta.   \tag{2}
\]
No contribution at frequency zero can occur in the Fourier transform of the square integrable gradient. In addition \(B\in L^2(dt\,d\theta)\), by the same change of variables applied to the Newtonian potential of \(e^{-ikd\cdot y}q\,dS_\Gamma\). Its gradient is locally square integrable and \(O(r^{-2})\) at infinity. This proves finiteness of \(\|Z\|^2\), using differentiability near \(k\).

### The frequency limit

Put \(b(t)=e^{-i(t-k)a}B(t)\), \(z(t)=t b(t)\), suppressing directions. For each direction \(b\) is the Fourier integral of a finite complex measure against \(e^{it u}\) with \(u\) in a fixed compact subset of \([0,\infty)\), with total variation uniformly bounded. Thus its Poisson mean with kernel \(\epsilon/(\pi((t-k)^2+\epsilon^2))\) is \(b(k+i\epsilon)\), by the elementary Fourier transform of the Poisson kernel. The Poisson mean of \(t b(t)\) equals \(\zeta b(\zeta)\) almost everywhere in direction. To see this, truncate to \(|t-k|\le M\). For the term with \(t-k\), the scalar integral on a frequency \(u\) reduces to
\[
  \frac{2i\epsilon}{\pi}e^{iku}
       \int_0^M\frac{v\sin(vu)}{v^2+\epsilon^2}\,dv.
\]
It is uniformly bounded in \(M,u\) for fixed \(\epsilon\), by subtracting \(1/v\) above \(v=\epsilon\) and using the bounded sine integral. Its limit for \(u>0\) is \(i\epsilon e^{iku-\epsilon u}\) by the Fourier transform of the Poisson kernel or a residue computation. At \(u=0\) the integral vanishes. There is no atom at \(u=0\) for almost every direction since \(b\in L^2(dt)\) there, so the measure has an \(L^2\) density by Plancherel. The Poisson integral itself converges absolutely almost everywhere by Cauchy-Schwarz. These arguments also justify integration in direction.

Expand \(|z(t)|^2\) about \(z(k)=kF\). By dominated convergence for the squared difference and the last Poisson identity for the cross term, (2) equals
\[
 \frac{k^2}{16\pi^2\epsilon}\int|F|^2
  +\|Z\|^2-\frac{k^2}{8\pi^2}\int
        \big(\Im(\bar F B'(k))-a|F|^2\big)+o(1).                          \tag{3}
\]

### The spatial limit

The outgoing expansion of \(P_\zeta=(\nabla-i\zeta d)\psi_\zeta\) is
\[
 P_\zeta(r\theta)=\frac{e^{i\zeta r}}r
  \left(A_\zeta+\frac{D_\zeta}r+O(r^{-2})\right),\quad
 A_\zeta=\frac{i\zeta}{4\pi}(\theta-d)B(\zeta,\theta),\quad
 D_\zeta=\frac{\Delta_{S^2}A_\zeta}{2i\zeta}.
\]
These are the uniform differentiated kernel expansion and the equation for the second coefficient obtained by substituting in Helmholtz. At real \(k\),
\[
 L_k=2\Re(\bar A_k\cdot D_k)=\frac{1}{k}\operatorname{div}_{S^2}J,\qquad
 J=\Im\sum_j\bar A_{k,j}\nabla_{S^2}A_{k,j}
     =\frac{k^2g}{8\pi^2}\Im(\bar F\nabla_{S^2}F).
\]
In particular \(\int L_k=0\), proving existence of \(C\) by radial integration.

On integrating the squared gradient of \(\eta_\zeta\) outside a fixed large sphere of radius \(R_0\), the leading term is
\[
 \int \frac{|A_\zeta|^2 e^{-2\epsilon R_0g}}{2\epsilon g}
  =\frac{k^2}{16\pi^2\epsilon}\int |F|^2
    -\frac{k^2}{8\pi^2}\int\Im(\bar F B'(k))-R_0\int|A_k|^2+o(1).
\]
The \(r^{-1}\) term in the radial energy uses
\[
 \int_{R_0}^\infty e^{-2\epsilon r g}\frac{dr}{r}
     =-\log\epsilon-\log g+c(R_0)+O(\epsilon g).
\]
This follows by splitting the exponential integral at one. The difference \(L_\zeta-L_k=2\Re(\bar A_\zeta\cdot D_\zeta)-L_k\) is uniformly \(O(\epsilon)\), and \(\log g\) is integrable. The only contribution in the limit from this term is therefore
\[
 -\int L_k\log g=\frac1k\int J\cdot\nabla_{S^2}\log g
      =-\frac{k}{8\pi^2}\int d_T\cdot\Im(\bar F\nabla_{S^2}F).
\]
One may integrate by parts off a small cap about \(d\) since \(J=O(g)\) and the boundary term tends to zero. All faster-decaying terms converge by uniform domination, as does the integral on the bounded ball by local layer continuity. Together with \(-R_0\int |A_k|^2\) these regular terms give precisely \(C\). Comparing with (3) cancels the density-modulation derivative and gives (1).

Finally the representation of the physical zero-extended total by \(p+\psi\) follows from its conormal jump and outgoing uniqueness. The interior plane contributes no \(P\) energy. The asserted cancellation uses equality as complex smooth functions on the sphere and hence equality of their angular derivatives.
