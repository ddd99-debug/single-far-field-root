# Proposition 354. A positive outward integral for the outgoing continuation of arbitrary harmonic data

## statement

Fix a center \(c\) and an outgoing Helmholtz germ \(s\) at infinity, smooth outside some ball, with FF4 coefficient \(F\). Take real orthonormal spherical harmonics and let \(F_{\ell j}\) denote the coefficients of \(e^{ikc\cdot\omega}F(\omega)\). Define the decaying harmonic germ at infinity
\[
 h(c+r\omega)=\sum_{\ell,j} h_{\ell j}r^{-\ell-1}Y_{\ell j}(\omega),
 \qquad h_{\ell j}=\frac{i^\ell(2\ell-1)!!}{4\pi k^\ell}F_{\ell j},
 \qquad (-1)!!=1.                                                    \tag{354.1}
\]
This correspondence is a bijection of outgoing germs and decaying harmonic germs (harmonic here allows complex values). Write \(\Lambda Y_{\ell j}=(\ell+1/2)Y_{\ell j}\). Choose \(R\) sufficiently large for convergence in a neighborhood of its sphere. Let
\[
 \begin{split}
  E_F(x)&=\frac{ik}{16\pi^2}\int_{S^2} e^{ik\eta\cdot x} F(\eta)\,d\eta,\\
  C_R(r,\omega)&=\sum_{n=1}^\infty
    \frac{(k/2)^n R^{n+1/2}}{(n-1)!}\,\psi_n(r)
                    (n-\Lambda)^{-1} h(c+R\,\cdot\,)(\omega),\\
  B(t,r)&=\frac{k\sqrt t}{2\sqrt{t-r}}\,I_1(k\sqrt{r(t-r)}),
                    \qquad 0<r<t ,
 \end{split}                                                        \tag{354.2}
\]
where \(I_1\) is given by the series of \(J_1\) with all positive coefficients. Then
\[
 \boxed{\displaystyle
    s(c+r\omega)=E_F(c+r\omega)-C_R(r,\omega)
          + h(c+r\omega)+\int_r^R B(t,r)h(c+t\omega)\,dt .}           \tag{354.3}
\]
The kernel \(B\) is strictly positive. The full correction in (354.2) is known from the one outgoing pattern.

The formula is valid in open sectors of real inward radial continuation from that sphere. Continuation of \(h\) on such a sector is equivalent to continuation of \(s\) there. Smooth one-sided limiting values are preserved on compact subregions away from the center where the radial integrals remain in the continued region. In particular the original zero condition on any such reached wall is precisely the vanishing of the right side of (354.3) **plus \(e^{ikd\cdot x}\)**. The correction \(E_F\) is part of \(s\), not a freedom in the physical input.

## proof

Choose any spherical cutoff of the outgoing germ, leaving it unchanged outside a large sphere and zero inside a slightly smaller sphere. The residual \(\mu=(\Delta+k^2)s_{\rm cut}\) is smooth compactly supported, and \(s_{\rm cut}=-G_k^+*\mu\) by the fundamental solution and outgoing uniqueness. The Newton potential \(-N*T_c\mu\) has exterior harmonic coefficients
\[
 -\frac1{2\ell+1}\mu\big(V[r^\ell]Y_{\ell j}\big)
       =-\frac{(2\ell-1)!!}{k^\ell}\mu\big(j_\ell(kr)Y_{\ell j}\big)
\]
by Proposition 351. These equal (354.1) by spherical expansion of the plane in \(F=-\mu(e^{-ik\eta\cdot x})\). Here \(j_\ell\) is the spherical Bessel function, with series \(k^\ell V[r^\ell]/(2\ell+1)!!\). For the angular expansion one may integrate \(e^{iu t}\) against \(P_\ell(t)\) on \([-1,1]\), using Rodrigues' formula and \(\ell\) integrations by parts to obtain \(2i^\ell j_\ell(u)\) by expansion. The addition formula then gives \(4\pi i^\ell j_\ell(u)\) as the angular multiplier. This proves convergence and independence of the cutoff. The same argument gives \(h=-N*T_c\mu_D\) at the end for a true wall source \(\mu_D=q_D\,dS\), since the measured radiation has the same representation.

To prove the converse, prescribe any decaying harmonic germ. Its coefficients satisfy \(\|h_\ell\|_2\le C R_0^{\ell+1}\) on every sphere \(R_0\) far enough out, by harmonic expansion at infinity. Inverting (354.1) gives an entire angular series on the complex sphere, with factorial decay on real spherical harmonics. We verify that the outgoing mode with the correct leading singular power has the desired formula.

For \(r>0\) define the meromorphic continuation in \(b\) of \(V[r^b]\) by the series of Proposition 351. At \(b=-\ell-1\) the value is the real radial solution
\[
      Y_\ell^0(r)=r^{-\ell-1}\sum_{j\ge0}
         \frac{(-k^2 r^2/4)^j}{j!(1/2-\ell)_j}
                       =-\frac{k^{\ell+1}}{(2\ell-1)!!}y_\ell(kr),
\]
where \(y_\ell\) is the spherical Neumann function. The series solves the radial equation with the singular leading coefficient one and only increments by even powers. This fixes the solution uniquely with that parity, and the usual \(y_\ell\) has it by recurrence from \(-\cos(u)/u\). The outgoing radial solution with this singular part is
\[
            Y_\ell^0(r)+i\frac{k^{\ell+1}}{(2\ell-1)!!}j_\ell(kr).
\]
Its FF4 is \(4\pi(-i)^\ell k^\ell/(2\ell-1)!!\), by the outgoing leading term of \(j_\ell+i y_\ell\), obtained also by the elementary recurrence. The sum of the regular terms with coefficients \(h_{\ell j}\) gives precisely \(E_F\). On any compact radial interval above \(R_0\) the singular-power series converges after angular summation, with all derivatives, since \(|(1/2-\ell)_j|\ge 2^{-j}\) and the radial leading powers give geometric decay. Thus the solution is outgoing: on a fixed sphere in this range its smooth Cauchy data are limits of the finite outgoing sums. The exterior Green representation on that sphere passes to the limit with the radiation and its full far field. Uniqueness follows by the outgoing far-field uniqueness theorem.

The kernel expansion in Proposition 351 gives for \(\Re b\ge0\)
\[
      V[r^b]=r^b-\sum_{n\ge1}
         \frac{(k/2)^n}{(n-1)!}\psi_n(r)
                    \frac{r^{b+n+1/2}}{b+n+1/2}.
\]
The series continues normally on compact sets of \(b\) away from the poles, so this holds at \(b=-\ell-1\). For \(t>r\) the series continuation of \(A(r,t)\) with the variables in **this order** equals \(B(t,r)\). Integrating its series against \(t^{-\ell-1}\) from \(r\) to \(R\) gives the difference of the powers \(R^{n-\nu_\ell}-r^{n-\nu_\ell}\) divided by \(n-\nu_\ell\). Hence
\[
  Y_\ell^0(r)=r^{-\ell-1}+\int_r^R B(t,r)t^{-\ell-1}\,dt
       -\sum_{n\ge1}\frac{(k/2)^n}{(n-1)!}\psi_n(r)
                               \frac{R^{n-\nu_\ell}}{n-\nu_\ell}.
\]
Summation gives (354.3), since \(h_{\ell j}R^{n-\nu_\ell}=R^{n+1/2}h_{\ell j}R^{-\ell-1}\). The angular resolvents have norm at most two. The geometric angular decay on a slightly smaller sphere and the factorial convergence in \(n\) give real analyticity of the correction at every \(r>0\). For example each angular series extends to a common small complex rotation neighborhood of the real sphere by the exponential-in-degree bound of the rotation matrices, obtained by diagonalizing a rotation about a real axis with weights between \(-\ell\) and \(\ell\).

On any smaller sector along an outside-to-inside radial segment carrying \(h\), the right side continues real analytically by the integral formula, since \(B\) has a convergent series at the diagonal. Thus it continues the Helmholtz germ. Conversely given the continued \(s\), solve the upper triangular integral equation for \(h\) on the segment. Successive iterates of a bounded kernel cost the \(j\)-th power of the length divided by \(j!\), proving uniqueness and convergence. On compact segments with \(r>0\), the same bounds with a slightly larger kernel constant hold along the straight complex integration segments for nearby complex endpoints and angular parameters, by analytic extension from a compact real neighborhood. This gives real analyticity of the solution, so it stays harmonic by continuation from the initial annulus. Differentiation of the real integral and of the Volterra equation gives the asserted smooth limiting values. No claim about an inward passage through an uncontinued interval is made.

# Proposition 355. Restarting the positive integral on arbitrary passages and some limits of its sign

## statement

Let a Helmholtz germ \(u\) be given around the spherical patch \(c+R\omega,\ \omega\in O\), where \(O\subset S^2\) is open. Let \(0<r_0<R\). On an open inward radial sector \(r_0<r\le R,\ \omega\in O\), set
\[
       H(r,\omega)=u(c+r\omega)-
                        \int_r^R A(t,r)u(c+t\omega)\,dt .
\]
Then \(H\) solves a Poisson equation with entirely prescribed forcing
\[
 r^2\Delta H=
 R^2\left[A(R,r)\partial_R u(c+R\omega)
                -\partial_1 A(R,r)u(c+R\omega)\right].              \tag{355.1}
\]
Its starting Cauchy data are \(H(R)=u(R),\
 H_r(R)=u_r(R)+(k^2R/4)u(R)\). One recovers
\[
                    u(r)=H(r)+\int_r^R B(t,r)H(t)\,dt                \tag{355.2}
\]
with the strictly positive kernel of Proposition 354. The equivalence includes analytic continuation on this sector and one-sided smooth limits on smaller closed subsectors. It can be restarted along any finite polygonal path in the own exterior, including paths ending normally at the wall. No star-shapedness is required.

## proof

Apply the transposed calculation of Proposition 352 on the finite sector to a test supported away from the lateral edges and the two ends. Since the integral starts at the center on tests, \(V\varphi\) still vanishes near the inner radius and the lateral edges. At the outer sphere its value is \(-\int A(R,r)\varphi(r)\,dr\) and its derivative has the same formula with \(\partial_1 A\). The boundary term in Green's identity is (355.1). Differentiation at the endpoint uses \(A(R,R)=k^2R/4\).

For completeness the Volterra inverse can be checked by monomials. Use the operator \(V\) on ordinary lower triangles as in Proposition 351. Write \(Dg(r)=g(r)+\int_0^r A(s,r)g(s)\,ds\), where \(A(s,r)\) is its positive series continuation for \(r>s\). On \(r^b,\ b\ge0\), the term of increment \(2j\) for \(D\) has coefficient
\[
                 (k^2/4)^j\,\frac{1}{j!(b+j+1/2)_j}.
\]
This follows from the same beta integral, with the factor \(s^h\) in place of \(r^h\) in the kernel series. In \(DV[r^b]\) at increment \(2m\), \(m>0\), the coefficient divided by \((k^2/4)^m\) is
\[
       \sum_{j=0}^m
       \frac{(-1)^j}{j!(m-j)!\,(b+3/2)_j
                                    (b+m+j+1/2)_{m-j}}=0 .
\]
Indeed the reciprocal product of rising factors is
\((b+j+3/2)_{m-1}/(b+3/2)_{2m-1}\), and the alternating binomial sum kills this polynomial of degree \(m-1\). Boundedness on each finite radial interval and polynomial density give the inverse, with the other order following from Volterra invertibility. Taking adjoints and restricting to the upper triangle of the sector gives exactly (355.2).

For the converse take the solution of the analytic continuation problem (355.1) agreeing with the original \(H\) near the starting patch. Its inverse (355.2) is analytic on the continued sector by the analytic kernel and integration on compact intervals. The equation of \(u\) holds by identity from the initial patch. One could equivalently continue a harmonic germ after subtracting a particular Poisson solution. On any compact smaller sector take a smooth cutoff of the prescribed forcing equal to one on a neighborhood and use minus its Newton potential. This potential is analytic wherever the forcing is analytic, for instance by locally subtracting an analytic Cauchy solution for the Poisson equation and using harmonic regularity. Smooth limits pass in both integrals by differentiation. To restart, take the next center on the extension of the straight segment beyond its destination so that all the radii stay positive. The top sphere can be reduced to any small open angular patch inside the already reached neighborhood. A compact interior segment has positive clearance and fits such a sector. The final normal segment to a smooth boundary has the needed one-sided version by a short collar, working to the first boundary in each nearby direction. Interior polygonal paths exist in every connected open exterior. The formula continues a specified germ along a specified available path. Two different paths in different exteriors need not assign the same continuation in hidden fluid.

**Sign test.** Positivity in (355.2) gives a necessary sign change or identical vanishing of each real projection of \(H\) on a segment \([r,R]\) when \(u(r)=0\). It does not imply that \(u\) has only one zero. Even the smooth entire Helmholtz solution
\[
                    u(x)=e^{ib x_2}\sin(a x_1),
                     \qquad a,b>0,\quad a^2+b^2=k^2
\]
on a sector based at zero about \(e_1\) gives arbitrarily many successive full transverse zero patches if \(R\) is large. Its two quadratures are independent and (355.1)–(355.2) hold on every such sector. It has neither the incident atom and outgoing end nor closed walls. Thus replacing the forcing by a free harmonic unknown, or using just a local positivity argument, cannot justify uniqueness.
