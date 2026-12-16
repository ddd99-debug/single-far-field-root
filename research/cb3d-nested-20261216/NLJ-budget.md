# NLJ. Absolute flux and factorial wall pressure cost at a true axial match

Research derivation, not independently audited. No estimate here asserts that a second wall is impossible.

Use the actual unit incident plane \(p=e^{ikz}\), \(d=e_3\), with origin on the rotation axis and a harmless constant phase removed. Put \(s=U-p\) and \(s(R\omega)=e^{ikR} f(\omega)/R+O(R^{-2})\). Every derivative below is a physical three-dimensional derivative. Axial volume and surface integration thus have weights \(2\pi\rho\,d\rho\,dz\) and \(2\pi\rho\,ds\). At a strict nested match the equality of measured complex columns gives a common field in the exterior of \(B\) by Rellich and connectedness. The inner total is smooth through \(B\) and zero on its whole wall. The outer body is axial by the rotation-generator and boundary Cauchy argument. The shell is \(\Omega=B\setminus\bar A\), the normals \(\nu_D\) are material-outward on both walls, and \(q_D=\partial_{\nu_D}U\) is the actual complex pressure from each body's own fluid.

## NLJ-01. The single-body outgoing budget with a support function

For a body \(D\), not required to be convex, set
\[
   h_D(\xi)=\max_{y\in\bar D}y\cdot\xi,\qquad
   \phi_D(x)=\sup_{\theta\in S^2}
                 \{\theta\cdot x-h_D(\theta-d)\}.
\]
The latter is 1-Lipschitz, agrees with \(z\) on \(\bar D\), and is \(R-h_D(\omega-d)+O(R^{-1})\) uniformly at \(R\omega\). Indeed testing \(\theta=\omega\) gives the lower bound, and the excess over it is at most the maximum of \(-R|\theta-\omega|^2/2+C|\theta-\omega|\) by boundedness of \(D\). Every maximizing \(\theta\) is \(O(R^{-1})\) from \(\omega\); at differentiability points \(\nabla\phi_D\) equals such a maximizer.

For a scalar Helmholtz field \(v\), write \(J(v)=\Im(\bar v\nabla v)\),
\[
 \mathcal F_\phi(v)=
 2\Re\big((x\cdot\nabla\bar v)\nabla v\big)
 -x(|\nabla v|^2-k^2|v|^2)+\nabla |v|^2-2k\phi J(v),
\quad
 \mathcal E_\phi(v)=|\nabla v|^2+k^2|v|^2-2k\nabla\phi\cdot J(v).
\]
Direct differentiation using \(\nabla\cdot J=0\) gives \(\nabla\cdot\mathcal F_\phi=\mathcal E_\phi\) distributionally for Lipschitz \(\phi\). The density is \(|\nabla v-ik(\nabla\phi)v|^2+k^2(1-|\nabla\phi|^2)|v|^2\), nonnegative for the chosen \(\phi\). At a sphere of radius \(R\) the normal flux is
\[
  R|\partial_R v-ikv|^2-R|\nabla_{\tan}v|^2
       +\partial_R|v|^2 +2k(R-\phi)J_R(v).
\]
For a smooth compact-source outgoing field \(v\) of amplitude \(b\), its integrated limit is \(2k^2\int h_D(\omega-d)|b(\omega)|^2d\omega\) by the differentiated expansion. The divergence formula applies to a smooth truncated exterior directly by Lipschitz regularity. The monotone integral of the density has finite limit. If this integral vanished, \(\nabla |v|^2\) would vanish almost everywhere and outgoing decay on the connected exterior would force \(v=0\).

At a genuine wall, \(s=-p,\ \nabla s=\nu_D q_D-ikdp\). Putting \(Q_D=\bar p q_D\), the boundary expression reduces exactly to
\[
           \mathcal F_z(s)\cdot\nu_D
                    =(x\cdot\nu_D)|q_D|^2-2\Re Q_D.
\]
In fact \(J_\nu(s)=k\,d\cdot\nu_D-\Im Q_D\) cancels the two phase terms of the stress; the normal derivative of \(|s|^2\) is \(-2\Re Q_D\). Thus
\[
 I_{D,0}:=\int_{G_D}\mathcal E_{\phi_D}(s)
   =2\Re\int_{\Gamma_D} Q_D
      -\int_{\Gamma_D}(x\cdot\nu_D)|q_D|^2
      +2k^2\int_{S^2}h_D(\omega-d)|f|^2>0.                    \tag{1}
\]
No sign of \(x\cdot\nu_D\) is needed. The pure plane cannot be transparent at a nonempty sound-soft body by Rellich and its nonzero boundary modulus.

## NLJ-02. The complete positive jet budget and its mixed-wave check

Use \(P_j\) for Legendre polynomials and \(\mathcal L=1+\Delta/(2k^2)\). For real orthonormal homogeneous spherical harmonics \(Y_{j\ell}\), put
\[
  v_{j\ell}=\left(\frac{4\pi}{2j+1}\right)^{1/2}
       Y_{j\ell}(\nabla/(ik))s,\quad
  I_{D,j}=\sum_\ell\int_{G_D}\mathcal E_{\phi_D}(v_{j\ell}),\qquad
  E=|\nabla U-ikdU|^2=|\nabla s-ikds|^2.
\]
Define \(Q_j^*(t)=(P_j(t)-1)/(t-1)\), with \(Q_0^*=0\). Use the entire polynomial also at \(t=1\). Then the absolute identity is
\[
 0<I_{D,j}=I_{D,0}+a_{D,j},\qquad
 a_{D,j}=-\frac{1}{2k^2}\int_{\Gamma_D}
                 \partial_{\nu_D}\big[Q_j^*(\mathcal L)E\big]\,dS.        \tag{2}
\]
This involves only the actual pressure, the wall and its finite jets in addition to the quantities in (1). For instance \(a_{D,1}=k^{-2}\int_{\Gamma_D}(\operatorname{div}\nu_D)|q_D|^2\,dS\), since \(\partial_\nu E= -2(\operatorname{div}\nu_D)|q_D|^2\) on the zero wall by the Helmholtz equation in normal coordinates.

For (2), all the \(v_{j\ell}\) are outgoing and their spherical amplitudes have squared sum \(|f|^2\) by addition of harmonics. Thus the support-function term at infinity is unchanged. When computing the difference of wall fluxes one may use \(z\) instead of \(\phi_D\), since their values agree there. In the volume the affine multiplier has the exact identity
\[
      \sum_\ell\mathcal E_z(v_{j\ell})
              =P_j(\mathcal L)E .
\]
Indeed \(\mathcal E_z(v)=|(\nabla-ikd)v|^2\), the derivative operators commute, and the mixed differentiation formula of N75 applies to each of the three components. Explicitly \(\mathcal L\) on a product acts as \((\nabla_x/(ik))\cdot(\nabla_y/(-ik))\) before restriction to \(x=y\), with each squared operator equal to one, giving the usual spherical addition identity by homogenization. Hence the divergence of
\[
   \sum_\ell\mathcal F_z(v_{j\ell})-\mathcal F_z(s)
                     -(2k^2)^{-1}\nabla Q_j^*(\mathcal L) E
\]
vanishes. Its integrated flux on large spheres tends to zero. For the first difference the leading \(2k^2 R(1-\omega\cdot d)|f|^2\) contributions cancel, and the order-one contributions from \(J_R\) cancel after integration as follows. In fact for any outgoing scalar \(v\), \(\int_{S_R}J_R(v)\) and \(\int_{S_R}\mathcal F_z(v)\cdot\omega\) need not have the same asymptotics. One must check the subleading weighted term. This is done below. The remaining gradient term tends to zero since \(E=O(R^{-2})\) with ordinary outgoing power expansion and radial derivative \(O(R^{-3})\).

For the weighted current, let \(v=e^{ikR}R^{-1}(b+R^{-1}c+O(R^{-2}))\). Inserting the expansion in the equation gives \(c=\Delta_{S^2} b/(2ik)\). Consequently
\[
     J_R(v)= k |b|^2/R^2 +2k\Re(\bar b c)/R^3+O(R^{-4}).
\]
For the collection \(b_\ell=y_\ell f,\ y_\ell=(4\pi/(2j+1))^{1/2}Y_{j\ell}(\omega)\), the coefficients obey
\[
  \sum y_\ell^2=1,\qquad
  \sum y_\ell\nabla_{S^2} y_\ell=0,\qquad
  \sum y_\ell\Delta_{S^2} y_\ell=-j(j+1).
\]
Thus \(\sum \bar b_\ell c_\ell=\bar f c_s-j(j+1)|f|^2/(2ik)\), whose real part agrees with that of \(\bar f c_s\) pointwise. This proves the cancellation even with the nonconstant factor \(1-\omega\cdot d\). The other sphere terms vanish after integration as in (1). Flux balance now yields (2) with the material-outward normal.

The mixed-wave check is absolute. Subtract only the specified plane in a field with a smooth angular incoming correction. At the real end suppose
\(s=R^{-1}(e^{ikR}f_++e^{-ikR}f_-)+O(R^{-2})\)
with differentiated expansion. Then
\[
  \int_{S_R}\sum_\ell \mathcal E_{\phi_D}(v_{j\ell})\,dS
               =4k^2\|f_-\|_2^2+O(R^{-1}).
\]
Indeed \(\nabla\phi_D=\omega+O(R^{-1})\) almost everywhere and the incoming amplitudes acquire \((-1)^j y_\ell\), with squared sum unchanged. This estimate holds for almost every radius. Thus every \(I_{D,j}\) diverges linearly in the radial cutoff when \(f_-\ne0\). A nonzero smooth extra Herglotz density has such an incoming term. This test is lost if one cancels the tails of the two bodies before testing finiteness.

## NLJ-03. Factorial separation between the two wall sequences

At a strict nested match take a real smooth axial cutoff \(\chi=1\) near \(\bar A\), supported compactly in \(B\). It may be obtained by rotational averaging. Set
\[
  h_n^\chi=\Delta\chi-2ik\partial_z\chi+2n\,\frac{\partial_\rho\chi}{\rho},
  \quad F_0=\int_{\Gamma_A}\bar p q_A\,dS,\qquad
  M=\int_\Omega |U|^2 .
\]
The quotient is smooth at the axis by axial regularity. For every \(j\ge0\),
\[
 \boxed{\quad
 a_{A,j}-a_{B,j}+2k^2 M
     =\int_\Omega P_j(\mathcal L)E
 \ \ge\
 \frac{2(j+1)^2(2j)!\,|F_0|^2}
   {k^{2j}\int_\Omega \rho^{2j+2}|h_{j+1}^\chi|^2}\ .\quad}           \tag{3}
\]
In particular for every \(R_*>\max_{\bar A}\rho\) there is \(c>0\) such that this difference including \(2k^2M\) is at least \(c(2j)!/(kR_*)^{2j}\) for all \(j\). The axial extent does not enter the exponential base. Also \(F_0=-4\pi f(d)\ne0\). The sign convention follows by applying the outgoing kernel to the zero-extended source \((\Delta+k^2)U^0=q_A\,dS\); nonvanishing follows directly from the flux of \(s\), since
\[
 k\|f\|_2^2=\int_{\Gamma_A}J_\nu(s)\,dS=-\Im F_0 .
\]

For the equality in (3), \(P_j(\mathcal L)E-E=(2k^2)^{-1}\Delta Q_j^*(\mathcal L) E\). Integrate in the shell. Moreover \(\int_\Omega |\nabla U|^2=k^2M\) by both zero traces, and \(\int_\Omega J_z(U)=0\) by integrating the divergence of \(zJ(U)\). This proves \(\int_\Omega E=2k^2M\).

For the lower bound put \(D_+=\partial_1+i\partial_2\), \(V_n=(x_1-ix_2)^n\bar p\), and \(\Psi_n=D_+^n U\), \(n\ge1\). The polynomial is harmonic in the horizontal variables, so \(V_n\) solves the Helmholtz equation. The two distributions \(D_+^n U^0\) and \((1-\chi)\Psi_n\) differ by a compactly supported distribution. Applying \(\Delta+k^2\) and pairing with \(V_n\) therefore gives the same answer. Since \(D_+^n V_n=2^n n!\bar p\), the first pairing is \((-2)^n n! F_0\). The second is, by integration by parts on the support of the cutoff derivatives,
\[
 \int_\Omega \Psi_n\big(V_n\Delta\chi+2\nabla\chi\cdot\nabla V_n\big)
        =\int_\Omega\Psi_n V_n h_n^\chi .                            \tag{4}
\]
This compact argument works also when either body misses the axis. It uses no restriction to the propagating spectrum.

The harmonic polynomial \((\omega_1+i\omega_2)^j\) has squared spherical norm \(4\pi\,4^j(j!)^2/(2j+1)!\) by elementary integration. Expansion in the real orthonormal basis and Cauchy–Schwarz therefore yield, for any local field \(W\),
\[
 |D_+^j W|^2\le k^{2j} C_j P_j(\mathcal L)|W|^2,\qquad
               C_j=\frac{4^j(j!)^2}{(2j)!},
\]
where \(W\) solves the Helmholtz equation. Apply this to \(W=D_+U\), a combination of the first two entries of \((\nabla-ikd)U\) with coefficient norm \(\sqrt 2\). Positivity of the harmonic sum gives \(|\Psi_{j+1}|^2\le 2k^{2j} C_j P_j(\mathcal L)E\). Cauchy–Schwarz in (4) now gives exactly (3). To conclude, take the cutoff supported where \(\rho<R_*\); then \(|h_n^\chi|\le C_\chi(n+1)\).

## What the order does and does not imply

For all sufficiently large \(j\), the inner minus outer cost \(a_{A,j}-a_{B,j}\) is strictly positive with factorial growth. From (1), the common \(F_0\), and the usual dilation identity on the shell one gets
\[
       I_{A,j}-I_{B,j}
        =\int_\Omega P_j(\mathcal L)E
          -2k^2\int_{S^2}(h_B-h_A)(\omega-d)|f|^2d\omega .
\]
Indeed \(x\cdot\nabla\) applied in Green's formula to the zero-trace shell gives \(\int_{\Gamma_B}(x\cdot\nu_B)|q_B|^2-\int_{\Gamma_A}(x\cdot\nu_A)|q_A|^2=2k^2M\) by \([\Delta,x\cdot\nabla]=2\Delta\). The compact cutoff bound (4) itself still holds for mixed experiments and can be strong if their forward pressure pairing is nonzero. The pure condition makes the individual nonnegative exterior budgets finite and fixes \(F_0\) by the optical identity. There is no upper bound here on the inner wall cost relative to the outer one. Even a genuine single body with any enclosing cutoff has the same compact-source lower bound on the intervening region. The high costs therefore do not imply uniqueness.

## NLJ-05. Any enclosing cylinder and the optimal transverse radius

The exponential base in (3) can be sharpened to **any** enclosing circular cylinder of \(A\), with no restriction on the direction of its axis. This assertion concerns exposure of the same fixed measured column in different observation directions. No physical incident direction is changed.

Precisely, write
\[
   R_{\rm cyl}=\inf_{\Lambda\text{ line}}\max_{x\in\bar A}
                                  \operatorname{dist}(x,\Lambda).
\]
For every \(R>R_{\rm cyl}\) there is \(c_R>0\) such that
\[
     a_{A,j}-a_{B,j}+2k^2M\ge c_R\,\frac{(2j)!}{(kR)^{2j}}
        \qquad(j\ge0).                                                \tag{5}
\]
To prove it choose a cylinder of radius \(R'<R\) strictly containing \(\bar A\), with axis direction \(e\ne d\) satisfying \(f(e)\ne0\). This is possible by the small geometric slack and density of the nonzero directions of the nonidentically zero analytic far field. Fix orthonormal coordinates \(X_1,X_2\) transverse to that axis, measured from it, and set
\[
 L=X_1-iX_2,\quad D=\partial_{X_1}+i\partial_{X_2},\quad
 V_j=L^j e^{-ik e\cdot x},\qquad W=(\nabla-ikd)U .
\]
Choose \(\chi\) as before supported in both \(B\) and the chosen cylinder, without axial averaging. Here \(D\) denotes a differential operator only. As in (4) the distributions \(D^j(\nabla-ikd)U^0\) and \((1-\chi)D^jW\) differ by a compactly supported distribution. Testing after applying \(\Delta+k^2\) gives
\[
 (-2)^j j!\,ik(e-d)\int_{\Gamma_A} e^{-ik e\cdot x}q_A\,dS =
 \int_\Omega D^jW\,(V_j\Delta\chi+2\nabla\chi\cdot\nabla V_j).
\]
The constant factor follows by first moving \(D^j\) to the test and then moving \(\nabla-ikd\) to the resulting pure plane by bilinear distributional transposition. The norm of the left side is \(2^j j!k |e-d|\,4\pi |f(e)|\). The scalar expression multiplying \(D^jW\) has \(L^2\)-norm bounded by \(C(1+j)(R')^j\); there is no singular quotient at \(L=0\) because the polynomial is differentiated directly. By the harmonic estimate before (5),
\[
 |D^jW|^2\le k^{2j} C_j P_j(\mathcal L)E .
\]
Cauchy–Schwarz gives the claimed bound first with \((1+j)^{-2}(R')^{-2j}\) in place of \(R^{-2j}\); absorb the polynomial loss by \(R'<R\). In particular the lower exponential growth is uniform in the order, not merely a statement about a subsequence.

Taking the cutoff to be one on an arbitrary small closed neighborhood of \(\bar A\) makes the lower bound local to an arbitrarily thin prescribed *outer collar of A*. This is not a deformation of either body. The proof does not localize to a collar of \(B\) with the small radius of \(A\).
