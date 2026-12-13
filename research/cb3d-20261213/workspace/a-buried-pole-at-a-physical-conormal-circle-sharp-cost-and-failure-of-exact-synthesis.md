# Buried poles and a full circle of critical points in a fixed single-plane experiment

## Statement

For each prescribed \(k>0,d\in S^2\) there is a smooth connected solid torus \(A\) with connected full wall \(\Gamma\) and connected own exterior such that the Dirichlet total for \(p=e^{ikd\cdot x}\) has conormal \(q=0\) along a circle \(K\) of radius \(R>0\) about the incident axis. Its full far field determines \(A\) within the original CB class. Use any nonempty open wall patch \(O\). For a normal velocity \(a\) let \(V_a\) be its outgoing shape derivative with wall trace \(-qa\), and let \(F_a\) be its FF4, extending complex linearly from real velocities. Define the time-reversed outgoing response by
\[
 W_g=\overline{V_{\bar g}}-Hh_g,\qquad
 h_g(\omega)=-\frac{ik}{8\pi^2}\overline{F_{\bar g}(-\omega)},\quad
 Hh(x)=\int_{S^2}e^{ik\omega\cdot x}h(\omega)\,d\omega .
\]
For every material point \(z\) off the axis, the outgoing monopole \(P_z=e^{ik|x-z|}/(4\pi|x-z|)\) cannot be an exact \(V_a+W_g\), even with global smooth complex velocities. Their smooth trace range on the whole wall is dense and has infinite algebraic codimension among the traces of smooth outgoing solutions. The unavailable traces can be chosen to be linearly independent modulo the range and each to arise from a single material monopole.

There is an exact cost for approximation on the circle alone by true shape responses on any prescribed patch \(O\). Use normalized arc measure and set
\[
 \mathcal N_z(\epsilon)=\inf\big\{\|F_{\bar g}\|_{L^2(S^2)}:
 a,g\in C^\infty_c(O;\mathbb C),\
 \| (V_a+W_g-P_z)|_K\|_{L^2(K)}<\epsilon\big\}.
\]
Write \(z=(\rho\cos\psi,\rho\sin\psi,z_*)\) in cylindrical coordinates about \(d\), and let \(b\) be the height of \(K\). Then
\[
 \lim_{\epsilon\downarrow0}
 \frac{\log(2+\mathcal N_z(\epsilon))}
 {\log(1/\epsilon)\log\log(1/\epsilon)}
 =\frac{1}{\gamma},\qquad
 \cosh\gamma=\frac{R^2+\rho^2+(z_*-b)^2}{2R\rho}.                 \tag{1}
\]
This gives the same lower rate for a fit on the entire wall in the uniform norm. A norm of the wall velocities which controls their emitted FF4 also obeys the lower bound. Equality in (1) concerns the angular far-field norm in the circle experiment.

## Proof

Take the actual torus in the accompanying critical-circle construction, with the incident direction as vertical axis. Its physical conormal vanishes identically on \(K\). As a result
\[
                       (V_a+W_g)|_K=-(Hh_g)|_K.                    \tag{2}
\]
This holds for the whole wall as control patch as well. On a smaller disk of any nonempty \(O\), \(q\ne0\) by boundary unique continuation, so the derivatives \(V_{\bar g}\) achieve arbitrary compactly supported smooth Dirichlet traces on that disk. Their far fields are dense in \(L^2(S^2)\): a density orthogonal to them gives by Green's identity a Herglotz total with zero conormal in the disk. Its Dirichlet trace is zero there as well, so unique continuation and the outgoing condition force its entire incident wave, and hence the angular density, to vanish. Antipodal conjugation is isometric and (2) uses a fixed nonzero normalization. The accompanying full density proof gives the stronger statement that the traces of \(V_a+W_g\) from \(O\) are dense in \(C^\infty(\Gamma)\).

Write \(x(\phi)=(R\cos\phi,R\sin\phi,b)\). For \(w=e^{i(\phi-\psi)}\) the squared distance to \(z\) is
\[
 Q(w)=R^2+\rho^2+(z_*-b)^2-R\rho(w+w^{-1})
     =R\rho\, e^\gamma(1-e^{-\gamma}w)(1-e^{-\gamma}/w).
\]
The point \(z\) is off the axis and belongs to the open material. Thus \(Q\) has two distinct simple roots \(e^{\pm\gamma}\) and \(\gamma>0\). On the annulus between the roots, take the square root positive at \(w=1\). At the outer root \(s=e^\gamma\), the monopole has genuine algebraic singularity of order \(-1/2\), with nonzero leading coefficient. Every entire illumination on \(\mathbb C^3\), in particular every \(Hh_g\), restricts to a single-valued holomorphic function on all of \(\mathbb C^*\) under the same parametrization. Equality even just around \(K\) would extend the monopole through that outer root. This proves the exact obstruction.

In a small ball inside the material off the axis one may vary the height \(z_*\), while \(\rho,\psi\) stay fixed, on a subinterval where \(z_*\ne b\). This makes \(\gamma\) strictly monotone. Pick infinitely many such points with distinct \(\gamma\). In any nonzero finite linear combination, the summand with smallest \(\gamma\) has a branch singularity where all other summands are holomorphic. Therefore its trace lies outside the joint response space. The combination argument holds on the whole wall because it already holds on \(K\). Dirichlet traces of material monopoles are smooth and give their true outgoing exteriors by uniqueness.

For the exact cost normalize the circle \(L^2\) by \(d\phi/(2\pi)\). Parameterize the unit sphere by \(t=\omega\cdot d\) and \(\chi\), with measure \(dt\,d\chi\). In the input azimuthal mode \(e^{im\chi}/\sqrt{2\pi}\), the trace \(h\mapsto Hh|_K\) maps to the circle mode \(e^{im\phi}\) with coefficient
\[
 \sqrt{2\pi}\,i^m\int_{-1}^1 h_m(t)e^{ikbt}
             J_m(kR\sqrt{1-t^2})\,dt .
\]
Hence there is a single nonzero singular value per \(m\),
\[
 \sigma_m=\left(2\pi\int_{-1}^1 |J_m(kR\sqrt{1-t^2})|^2dt\right)^{1/2}>0,\qquad
 \sigma_m\asymp\frac{(kR/2)^{|m|}}{|m|!\,(1+|m|)^{1/4}}.       \tag{3}
\]
Indeed the bounded-argument Bessel series has relative remainder \(O((1+|m|)^{-1})\) after its first term, uniformly with the first factor pulled out even at zero. Also \(\int_{-1}^1(1-t^2)^{|m|}dt\asymp (1+|m|)^{-1/2}\). For any fixed low mode the small positive arguments near an endpoint show strict positivity. [NIST DLMF, Bessel generating function](https://dlmf.nist.gov/10.12.E1)

Let \(u_m\) be the Fourier coefficient of \(P_z(x(\cdot))\). For \(m\to+\infty\),
\[
 |u_m|=c_z\,e^{-\gamma m}m^{-1/2}(1+O(m^{-1})),\qquad c_z>0,       \tag{4}
\]
and the modulus is the same for \(-m\) by reflection about \(\psi\). To see (4) remove the azimuthal phase. The negative Laurent series is holomorphic for \(|w|>e^{-\gamma}\), in particular near and beyond the outer root. Subtracting it gives a power series in the disk \(|w|<s\). The factors in \(Q\) continue this series across a slightly larger circle cut outwards from \(s\). Locally the monopole is an analytic function plus \(c(1-w/s)^{-1/2}+O((1-w/s)^{1/2})\) with \(c\ne0\). In fact the sine part of \(\exp(ik\sqrt Q)/\sqrt Q\) is entire in \(Q\); the cosine part is \(Q^{-1/2}\) times an entire function taking value one at zero. The binomial coefficient of the leading term is \(s^{-m}(\pi m)^{-1/2}(1+O(m^{-1}))\), and the square-root remainder has coefficients \(O(s^{-m}m^{-3/2})\) by slit-domain singularity transfer. [Flajolet and Odlyzko, Corollary 3](https://algo.inria.fr/flajolet/Publications/FlOd90b.pdf)

Let \(L=\log(1/\epsilon)\). Given \(0<\delta<1\), take \(m=\lfloor(1-\delta)L/\gamma\rfloor\). By (4), \(|u_m|/\epsilon\to\infty\). From (2) and (3) every fit has \(\|h_g\|_2\ge (|u_m|-\epsilon)/\sigma_m\). Stirling's formula gives lower limit at least \((1-\delta)/\gamma\) in (1); let \(\delta\downarrow0\). For the upper bound take \(M=\lceil(1+\delta)L/\gamma\rceil\). Omitting all \(|m|>M\) costs \(o(\epsilon)\) in \(L^2(K)\). For the remaining coefficients the minimizing input in each mode is a multiple of the conjugate kernel in (3). Thus the finite polynomial is exactly attainable by a density of squared norm \(\sum_{|m|\le M}|u_m|^2/\sigma_m^2\), whose logarithmic norm is at most \(M\log M+O(M)\). By the patch density proved above, approximate the negative of this density in \(L^2(S^2)\) by an actual \(h_g\), close enough to use less than \(\epsilon/2\) in circle trace and adding at most one to the input norm. One may take \(a=0\). Since \(\|F_{\bar g}\|_2=(8\pi^2/k)\|h_g\|_2\), the constant drops out of (1). Letting \(\delta\downarrow0\) proves the upper limit. The lower bound for wall velocities follows, for example, from the smooth far-field kernel applied to the Dirichlet datum \(-q\bar g\), giving \(\|F_{\bar g}\|_2\le C\|g\|_{L^2(\Gamma)}\).

All the illuminations used for the wall derivatives are the one prescribed plane. The extra observations in this test are the far fields of shape perturbations. The critical-circle torus itself has a unique unperturbed column.
