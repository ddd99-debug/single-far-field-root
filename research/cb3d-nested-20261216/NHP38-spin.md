# NHP38-2. A marked first moment on both whole strip banks, with negative frequencies

Work in the actual one-axis-puncture setting, with equal thresholds \(q\) averaged over \([N,2N]\) on the blocks of NHP38-1. Use the notation of NLG37-low for \(K_q,d,\ell,\Phi\). Denote the inverse disk coordinate by \(z\), so \(b=\Phi(z(b))\). The comparison below uses the genuine radial mark \(r^2=XY\), transported on the actual normalization. At a real-meridian start \((x_0,\bar x_0)\) take the physical positive mark. Write \(r_0=|x_0|\). For a general fixed regular marked start use its own complex \(r_0\).

Stop at the first short hit at either projection. As before \(x\) is the contacting coordinate, \(y\) its actual partner, \(j=\pm1\) the winning sign at \(x\). At a tie choose a fixed rule. Put \(\zeta=z(x)\) in the limiting disk sense and \(H=\{|y|>1\}\). Define the positive half width \(h=(2q-\log N)/k\), the dimensionless coordinate \(t=y/h\), and
\[
 t_*=\Re t-ij,\qquad s(t)=\tanh(\pi t/4),\qquad S=s(t_*),\qquad
 \psi(t)=\sqrt{t/s(t)},\quad\psi(0)=2/\sqrt\pi.
\]
The square root here is the analytic continuation from zero on \(|\Im t|<2\). The quotient has neither poles nor zeros there. In particular \(|S|=1\).

On the exterior define \(D(b)=d/(b z(b))\), analytic and nonzero including at infinity. Its square root is chosen to be one there. The marked observable
\[
           Q=r\sqrt{D(X)}\sqrt{D(Y)},\qquad
           Q^2=d^2/(z(X)z(Y))
\]
has initial value \(r_0+O(\ell)\). At contact define \(V\) to be the nearer of the two square roots of \(S/\zeta\) to \(Q/(\sqrt{d h}\,\psi(t))\) when \(|\Im t|\le1.6\). Break ties measurably. Elsewhere choose either root. Below all estimates are for this **one choice simultaneously for all frequencies**. In every case \(V\) is unimodular and
\[
                             V\zeta=\overline V S .                   \tag{1}
\]

Write \(\mathbb E_q\) for the physical stopped expectation at a fixed threshold, and \(\langle |a_q|\rangle=N^{-1}\int_N^{2N}|a_q|\,dq\). Then, uniformly for all integers \(0\le m\le N^{0.005}\), and any disk analytic \(B_q\) with \(\|B_q\|_\infty\le1\),
\[
 \left\langle\left|
  \mathbb E_q[{\bf1}_H\sqrt{dh}\, V B_q(\zeta) S^m]
      -\frac{r_0}{\psi(0)}B_q(0)\,\mathbf1_{m=0}
                 \right|\right\rangle=o(1).                         \tag{2}
\]
The estimate has a common integrable majorant of vanishing mean for the errors, so one may take the supremum over the tests and indices before averaging, or just use arbitrary measurable choices. More importantly, setting \(B_q=1\) gives **all integer indices**:
\[
 \left\langle\sup_{|m|\le N^{0.005}}
  \left| \mathbb E_q[{\bf1}_H\sqrt{dh}\,V S^m]
        -\frac{r_0}{\psi(0)}\mathbf1_{m=0}\right|\right\rangle=o(1).
                                                                    \tag{3}
\]
Thus at each fixed finite Fourier resolution the first marked moment on the entire two-bank circle is the constant \(r_0\sqrt\pi/2\) times Haar measure, in the indicated averaged sense. No assertion of convergence against all continuous tests follows from an unbounded total variation. The expectation is unnormalized, without division by the high probability.

### Proof

For the tests first add a safety stop at either imaginary line \(\Im X=\pm1.5h\), \(\Im Y=\pm1.5h\). By NHP38-1 (5), the probability that this stop is earlier than the short contact is \(o(N^{-1.02})\) in the level average. Indeed before the safety cutoff of N245 it already entails a distant overshoot by at least \(cN\); if the cutoff of N245 comes first, that cutoff itself requires such an overshoot. Up to and including the new safety stop the scaled coordinates have imaginary parts at most \(1.5\) in modulus. However \(s^m\) for growing \(m\) is not bounded there by a fixed constant. We use a narrower temporary stop to handle growing frequencies.

Take instead the first lines at \(\pm(1+\epsilon_N)h\), where \(\epsilon_N=N^{-0.01}\). The probability of an earlier line is now \(o(N^{-0.99\cdot1.02})\), by the same argument with overshoot \(cN^{0.99}\). On the resulting strip \(|s(t)|\le1+C\epsilon_N\), by its bounded derivative through \(|\Im t|\le1.6\) and the bank value. Consequently the functions
\[
                         f_m(t)=s(t)^m/\psi(t)
\]
are uniformly bounded there for the stated indices. They satisfy \(f_m(t)=f_m(0)+O(|t|)\) for fixed small \(|t|\) uniformly in \(m\), by the same bound on a small disk and Cauchy. Also \(f_m(0)=\mathbf1_{m=0}/\psi(0)\).

On this stop use the actual holomorphic expression
\[
 Q\left[B_q(z(X)) f_m(Y/h)+ B_q(z(Y)) f_m(X/h)
                                           -B_q(0) f_m(0)\right].    \tag{4}
\]
The marked square root in \(Q\) is legitimate on the continued cover and requires no choice of an unwrapped angle in the plane. For fixed \(q,N\), compact exhaustion and optional sampling apply. In fact \(|d/z(b)|\le C(|b|+\ell)\) by the exterior expansion and distortion. At large modulus of either projection the other is bounded by R2243. Thus \(|Q|\le C\sqrt{1+|X|+|Y|}\), and the enclosing strip bounds all necessary moments of the path maximum by the corresponding powers of \(N\) (or use NHP38-1 §4). For bounded analytic disk tests, boundary values are taken by completing each projection separately to its disk exit as in N241. The contribution of the temporary line is \(o(1)\) in mean, by Cauchy–Schwarz using \(N^{1/2}o(N^{-0.99\cdot1.02/2})=o(1)\). The same line event can be deleted from the desired left side since \(\sqrt{dh}\le C\sqrt N\). At the start, \(B_q(z(X_0))=B_q(0)+O(\ell)\) uniformly by the disk bound and similarly for \(Y_0\). The value of (4) is therefore
\[
               r_0 B_q(0) f_m(0)+O(\ell+1/N).
\]

On the low part \(|y|\le1\) we have \(|Q|\le C\sqrt d\) at contact. On \(H\) the second summand in the brackets of (4), naming \(x\) first, differs from \(B_q(0)f_m(0)\) by \(O(d/|y|+\ell/N)\). Multiplication by \(|Q|\le C\sqrt{d|y|}\) gives an \(o(1)\) contribution in mean, since the mean of \(|y|\) on the stopped paths is \(O(N)\). It remains to replace \(Q f_m(t)\) by \(\sqrt{dh} V S^m\).

Indeed, with \(w=Q/(\sqrt{d h}\psi(t))\),
\[
  w^2=\frac{d/z(y)}{h\,\zeta\,\psi(t)^2}
       =\zeta^{-1}s(t)+O(\ell/N)
\]
uniformly, by \(|d/z(y)-y|\le C\ell\) and the bounded reciprocal of \(\psi\). For a root \(V\) of unit modulus chosen nearer to \(w\), \(|w+V|\ge1\). Thus \(|w-V|\le |w^2-V^2|\). Since both \(s(t)^m\) and \(S^m\) are bounded and \(|s(t)-S|\le C|t-t_*|\), the telescoping formula gives
\[
 |Q f_m(t)-\sqrt{dh} V S^m|
 \le C\sqrt{dh}
     \left[\ell/N+\min(1,(1+m)|t-t_*|)\right].                       \tag{5}
\]
On the nondeleted high events \(|t-t_*|=2|q-p_j(y)|/(kh)\). The level-averaged first moment of (5) is bounded by
\[
 C\ell/\sqrt N +
 C\sqrt N\left(\frac{1+N^{0.005}}N\right)^{0.503}
               \Big\langle\mathbb E_q\,{\bf1}_H|q-p_j(y)|^{0.503}\Big\rangle
                              =o(1)
\]
with the supremum of \(\ell\) in the block understood in the first term. Here \(1/2-0.995(0.503)<0\), and NHP38-1 supplies the height estimate. Every majorant above is independent of the particular test and frequency. This proves (2).

For \(l\ge1\), identity (1) gives
\(\overline{V S^{-l}}=\overline V S^l=V\zeta S^{l-1}\).
Use (2) with \(B_q(z)=z\) and \(m=l-1\). It gives zero to \(o(1)\) including \(l=1\), and completes (3).

### Scope

This result uses the genuine radial double mark, a property not recoverable by independently attaching random signs to high angles. Ordinary low angular completions are not used to link distinct marked germs. Formula (3) concerns the extra signed factor \(V\) and the ordinary simultaneous path law, in contrast to the full-fiber counting law N211. The instantaneous height step uses both the true free plane at the full complex coordinate and both radiation continuations. No corresponding height control follows for a mixed illumination without its additional complex incidence. The missing implication is an exclusion of such marked moments for a physical contour, or another way to use (2) to obtain the required full physical contradiction.
