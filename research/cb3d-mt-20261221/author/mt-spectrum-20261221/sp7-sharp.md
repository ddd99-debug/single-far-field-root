# Failure at the endpoint logarithmic weight

This is the reverse test for **sp7-wedge.md**. Use the same \(R,\gamma,L,S\) and put
\[
                  \Phi_\lambda(R)=R^2/\log^\lambda(e+R),
                         \qquad \lambda\le1 .
\]
For every \(L\ge0,\ \gamma>0\), control of point values in the missing quarter wedge fails even with the **unprojected** norm
\[
            \mathcal N(P)^2=\int_{a<-L}|P(X)|^2
                                  e^{-2\gamma\Phi_\lambda(R)}\,dX. \tag{J1}
\]
The counterexamples are real harmonic polynomials antisymmetric in \(a,u\), independent of \(s\), with all angular modes of absolute index below any preassigned \(m\ge2\) absent. In particular the failure persists when the projection in (W2) is subtracted, since that decreases the norm.

More precisely, for every \(a_0,u_0>0,\ a_0\ne u_0\) and any \(s_0\), the ratio of the absolute value at \(X_0=(a_0,u_0,s_0)\) to (J1) is unbounded in that class. This applies inside every ball about zero. The degree-\(m\) coefficient itself is also unbounded, even for \(L=0\). The second assertion gives a fixed derivative obstruction at the origin for \(m=2\).

## 1. Analytic consequence of a hypothetical estimate

Use the complex coordinate
\[
            z=(a+u+i(a-u))/\sqrt2=t+i x .
\]
This is an orthogonal change of the real transverse coordinates. Interchange acts by complex conjugation. Test only the real span of the polynomials \(P_n=\Im z^n\), \(n\ge m\). They are harmonic in three dimensions, and \(z=\rho e^{i(\pi/4-\phi)}\) in the original angular coordinate. Hence the prescribed parity and angular gaps hold.

If point evaluation were bounded by (J1), Hilbert space representation on the closed real span would give a real \(f\in L^2(a<-L,e^{-2\gamma\Phi_\lambda}dX)\) with
\[
     \int_{a<-L} P_n(X) f(X)e^{-2\gamma\Phi_\lambda(R)}\,dX
                                  =\Im z_0^n,\quad n\ge m ,
\]
where \(z_0\) corresponds to \(X_0\). Let \(\sigma\) be the signed pushforward of \(f e^{-2\gamma\Phi_\lambda}dX\) from that half-space to the \(z\)-plane, and \(\sigma^\#\) its pushforward by conjugation. Then
\(\nu=(\sigma-\sigma^\#)/(2i)\) is a finite complex measure supported in
\[
                         \{\Re z\le|\Im z|-\sqrt2 L\}.            \tag{J2}
\]
Its moments from degree \(m\) onward are \(\Im z_0^n\). Set
\[
              d\omega(z)=z^m\!\left[d\nu(z)-
                        \frac{d\delta_{z_0}-d\delta_{\bar z_0}}{2i}\right].
                                                                    \tag{J3}
\]
All its nonnegative integer moments vanish. With \(g(r)=r^2/\log(e+r)\) there is \(c>0\) such that
\[
                       \int e^{c g(|z|)}d|\omega|(z)<\infty .      \tag{J4}
\]
In fact \(g\) is increasing, \(|z|\le R\), and \(g(R)\le\Phi_\lambda(R)\) for \(\lambda\le1\). Cauchy–Schwarz with \(0<c<\gamma\) absorbs the polynomial factor and yields (J4). The atoms add only finite terms.

## 2. A flat transform on a sector of opening \(\pi/2\)

Let \(0<b<\Re z_0-|\Im z_0|\), possible since \(a_0,u_0>0\), and put
\[
       \mathcal S_b=\{w:\Re w>b+|\Im w|\},\qquad
                       G(w)=\int\frac{d\omega(z)}{w-z}.
\]
On the closed sector the distance to (J2) is at least \(b/\sqrt2+L\), by the two defining linear inequalities. Thus \(G\) is meromorphic there with two distinct, genuine, simple poles at \(z_0,\bar z_0\), and it is bounded outside neighborhoods of the poles. For large \(T=|w|\) in this closed sector all support including both atoms is uniformly separated from \(w\). The vanishing moments give, for every positive integer \(n\),
\[
                G(w)=\int (z/w)^n\,\frac{d\omega(z)}{w-z}.
\]
Use \(n=\lfloor c g(T)/2\rfloor\) in this formula. Uniformly for \(r\ge0\),
\[
            (r/T)^n e^{-c g(r)}\le C e^{-c_1 g(T)}.               \tag{J5}
\]
For \(r\le T/2\) use \(2^{-n}\). On \([T/2,T]\) use \(g(r)\ge g(T)/4\). For \(r>T\), \(g(r)/r\) is increasing, so \(g(r)\ge(r/T)g(T)\), and \(\log(r/T)\le r/T\) proves the last range. Equations (J4)–(J5) give
\[
                        |G(w)|\le C e^{-c_1 g(|w|)}               \tag{J6}
\]
uniformly for large \(w\) up to both rays.

## 3. Why this decay is impossible

Map the right half-plane into \(\mathcal S_b\) by \(w=b+\sqrt\zeta\), using the principal square root. With \(\zeta_1=(z_0-b)^2,\ \zeta_2=(\bar z_0-b)^2\), form
\[
                H(\zeta)=G(b+\sqrt\zeta)
                     \prod_{\ell=1}^{2}
                          \frac{\zeta-\zeta_\ell}
                               {\zeta+\overline{\zeta_\ell}} .
\]
Both poles are in the open right half-plane and the factors remove them. These factors have modulus at most one in that half-plane and modulus one on the imaginary axis. Thus \(H\) is bounded holomorphic and continuous at all finite boundary points. It is nonzero as a function because its value at either canceled simple pole is nonzero. On the imaginary axis (J6) gives for large \(|t|\)
\[
                |H(it)|\le C\exp\!\left(-c_2\frac{|t|}
                                                  {\log(e+|t|)}\right).
                                                                    \tag{J7}
\]

For completeness, a bounded holomorphic \(H\) of this type, not identically zero, cannot satisfy (J7). Fix \(A>0\) with \(H(A)\ne0\). After dividing by a constant assume \(|H|\le1\). Map the unit disk to the half-plane by \(\zeta=A(1+v)/(1-v)\). The mean inequality for the subharmonic logarithm on \(|v|=r<1\) bounds the circle average of \(-\log|H(\zeta)|\) above by \(-\log|H(A)|\). Fatou's lemma as \(r\uparrow1\), using continuity at finite points, gives
\[
                  \int_\mathbb R -\log|H(it)|
                                   \frac{A\,dt}{\pi(A^2+t^2)}
                           \le-\log|H(A)|<\infty .
\]
Here the boundary parametrization is \(t=A\cot(\arg v/2)\). But (J7) forces divergence by \(\int^\infty dt/(t\log t)=\infty\). This contradiction proves the point-evaluation assertion.

## 4. Even the first remaining coefficient is uncontrolled

Instead suppose the coefficient of \(P_m\) in the span of the \(P_n,\ n\ge m\), were bounded in (J1). Its representing measure \(\nu\) from §1 would satisfy \(\int z^n\,d\nu(z)=\mathbf 1_{\{n=m\}}\) for \(n\ge m\). Take now
\[
                        d\omega(z)=z^m d\nu(z)-d\delta_0(z).
\]
Again (J4) holds and all nonnegative moments vanish. For any \(b>0\), the transform \(G\) is bounded and holomorphic on \(\mathcal S_b\) since zero and (J2) are separated from that sector. The proof in §§2–3 applies without the two pole factors and gives \(G=0\) on every such sector. Along the positive real axis this gives
\[
               0=wG(w)=\int \frac{w}{w-z} z^m\,d\nu(z)-1,
                                  \qquad w>0.
\]
For \(z\) in (J2) one has \(|w/(w-z)|\le\sqrt2\), and \(z^m d\nu\) has no mass at zero. Dominated convergence as \(w\downarrow0\) gives \(0=-1\), a contradiction. This coefficient equals \((m!)^{-1}\partial_t^{m-1}\partial_x P(0)\) on the stated span.

Unboundedness here also supplies sequences of real finite harmonic polynomials of unit norm and unbounded chosen value or derivative, simply by taking successively larger ratios and normalizing. The corresponding projected norms are positive for a nonzero polynomial of the stated angular gap, because equality to a low trigonometric polynomial on an open angular interval implies the same equality on its full circle. The result obstructs a bounded polynomial continuation estimate at the endpoint. It is not an assertion that a particular physical nonlinear interpolation problem has no solution.
