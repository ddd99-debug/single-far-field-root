# Recovering both vertical focal circles of an axially illuminated elliptic ring torus

## Statement

Fix \(k>0,d\in S^2\) and the coefficient-one incident plane \(p=e^{ikd\cdot x}\). In cylindrical coordinates about an axis parallel to \(d\), let \(D\) be the solid obtained by revolving
\[
             (\rho-R)^2/a^2+(z-z_c)^2/b^2<1,\qquad R>a>0,\quad b>0 .
\]
Use the original complete sound-soft wall, connected material and connected own exterior, with the full complex FF4. Orient the \(z\) axis along \(d\). The top and bottom heights of the convex scattering support in ordinary \(z\) coordinates are
\[
                 z_c\pm\sqrt{\max(b^2-a^2,0)}.                        \tag{1}
\]
They are determined by this one column through the evanescent indicator or the halfspace continuation threshold.

If \(b>a\), write \(c=\sqrt{b^2-a^2}\). At the top critical plane \(z=z_c+c\), the points where the upper halfspace Helmholtz germ fails to extend through the plane are exactly the circle \(\rho=R\). The lower plane has the same conclusion from below. Thus the data determine the axial center height, the center circle radius and the vertical focal length. Two vertically elliptic axial rings giving the same data must be confocal, and cannot give the data of a circular or horizontally elliptic axial ring. The horizontal zero vertical thickness in (1) holds for all ratios \(R>a>b\).

## Proof

Set \(z_c=0\) by translation, retaining the incident phase. Let \(K_F\) be the nonempty compact convex scattering support of the nonzero physical column. Its height \(h=h_{K_F}(e_z)\) is the least upper continuation height. The outgoing field extends throughout \(z>h\) and has equivalent smooth compact sources in \(z<h+\epsilon\) for every \(\epsilon>0\). The sources follow by gluing to the complement of a ball and applying a smooth cutoff. The exact evanescent support formula is verified in run 20261130T092658Z_83008831b0ca; see also Potthast–Sylvester–Kusiak, Lemmas 3.1–3.3, https://sites.math.washington.edu/~sylvest/papers/rangetest.pdf. One point of \(z=h\) must lack an upper-side local continuation. Otherwise cover the bounded part of the plane by finitely many smaller balls carrying continuations, glue the larger balls centered on the plane by agreement on their upper sides, and use the far exterior for the remainder, giving a strictly lower continuation height. The analytic physical wall gives \(h<b\) by the same argument at the top of the torus. Smooth volume sources can be averaged about the axis without changing the datum or the halfspace.

Write \(\alpha=\rho+iz,\ \beta=\rho-iz\). Away from \(\rho=0\) the weighted axisymmetric total \(\psi=\sqrt{\rho}\,U\) satisfies \(\psi_{\alpha\beta}=-\{k^2+(\alpha+\beta)^{-2}\}\psi/4\). For \(b>a\) write \(a=c\sinh p_0,\ b=c\cosh p_0\), and set
\[
   A(s)=R+ic\cosh s,\quad B(t)=R-ic\cosh t,\quad \alpha=A(s),\quad\beta=B(t).
\]
The real meridian has \(s=\tau+i\theta,\ t=\tau-i\theta\), \(\rho=R-c\sinh\tau\sin\theta,\ z=c\cosh\tau\cos\theta\), and wall \(\tau=p_0\). Off the focal segment the real positive coordinate \(\tau\) and the angular coordinate modulo \(2\pi\) are unique. For \(a>b\) put \(c=\sqrt{a^2-b^2},\ a=c\cosh p_0,\ b=c\sinh p_0\), and take \(A(s)=R+c\cosh s,\ B(t)=R+c\cosh t\). Then \(\rho=R+c\cosh\tau\cos\theta,\ z=c\sinh\tau\sin\theta\). In either set of variables the composed field satisfies \(\psi_{st}=W\psi\) with \(W=-A'(s)B'(t)\{k^2+(A+B)^{-2}\}/4\).

Consider a height \(H=h>0\) at or above the upper focus in the vertical case, or above zero in the horizontal case. A material interior point on that plane off the focal segment has \(0<\tau<p_0\). The height increases strictly as the elliptic radius increases along its fixed angle: \(\cos\theta>0\) in the vertical case, \(\sin\theta>0\) in the horizontal case. Its outward wall point therefore has height \(H_0>H\). Use a smooth compact equivalent source below \(H+\epsilon<H_0\). The characteristic data with either variable fixed at its wall value and the other's real part increased above \(p_0\) continue along every needed finite interval. Indeed \(\Im A(s)\) and \(-\Im B(t)\) are at least \(H_0\) on these two rays, above both signed source meridians.

For detail, the squared complex distance around a source azimuth at real \((r',z')\) is
\[
    \rho^2+r'^2+(z-z')^2-\rho r'(\eta+\eta^{-1}).
\]
Its two nonzero roots in \(\eta\) collide only when \(\alpha=\pm r'+iz'\) or \(\beta=\pm r'-iz'\). Avoiding these and \(\rho=0\), transport the initial angular contour and its square-root sheet by local isotopies of the separated roots fixing 0 and infinity. The resulting integrals give holomorphic germs; on a fixed compact target path take finitely many local choices for the compact real source region and integrate a partition of unity. At source radius zero the polynomial is independent of angle and nonzero all along the path. For all sufficiently small source radii there is then no zero on the original unit contour, uniformly along that compact path. The same undisplaced contour works there. Also \(A+B\) cannot vanish on either data ray: its imaginary part does not vanish at unequal positive real offsets in the stated angular sectors, and at the initial point the radius is positive. All starting values come from the true upper physical branch. This uses the angular period continuation proved for horizontal rings in native run 20261129T114259Z_ddc4eae9afef.

Center offsets \(x,y\) at the two wall values \(p_0+i\theta,p_0-i\theta\), write \(\Psi\) for the composed field and \(W_0\) for the translated coefficient. The wall identity is \(\Psi(x,-x)=0\) locally by continuation from purely imaginary \(x\). To obtain the second negative axis from the positive first one, put \(F_1(x)=\Psi(x,0)\). For \(0\le u\le p_0-\tau\) solve on \(0\le r,l\le1\)
\[
 T_u(r,l)=F_1(ru)-F_1(lu)
           -u^2\int_l^r\!\int_0^l W_0(vu,-hu)T_u(v,h)\,dh\,dv.
\]
Near zero this is the integrated equation for \(\Psi(ru,-lu)\) with its diagonal wall value. Iteration converges uniformly on compact complex parameter neighborhoods because the successive inner variables are ordered and all signed outer intervals have length at most one, giving a factorial denominator. Thus \(T_u(0,1)\) continues \(\Psi(0,-u)\). Interchange the axes to obtain \(\Psi(-u,0)\). Throughout these mixed rectangles one real part is at least \(p_0\), the other is between \(\tau\) and \(p_0\); at unequal real parts the imaginary part of \(A+B\) does not vanish, and their equality there is the wall vertex. In the remaining two-negative square equality gives the real meridian radius \(\rho\ge R-a>0\). Ordinary characteristic rectangle integration of the PDE with the two axis data, with iterates bounded by \((C|xy|)^j/(j!)^2\), now continues the solution down to the real target \(x=y=\tau-p_0\). Each compact construction persists on complex parameter neighborhoods. It gives a local holomorphic function of the two independent characteristic variables, since \(A',B'\) are nonzero there. Real axial rotation gives the local spatial Helmholtz germ as \(\rho>0\). The real elliptic radial path until its endpoint is in \(z>H\), so these germs agree with the upper branch along that path by uniqueness.

At exterior points on the same height plane the true fluid germs agree with the upper branch: from a positive-height exterior point one can go vertically upward to infinity since the ring's radial solid intervals shrink with height. At physical wall contacts its analytic collar gives the extension as well. The axis stays in the fluid. Thus \(h>c\) for a vertical section and \(h>0\) for a horizontal section would each give continuation at every point of the critical plane, a contradiction. Reflection of the coordinate argument to the lower side works with either sign of axial incidence. Therefore \(K_F\) lies in \([-c,c]\) vertically in the first case and in \(\{z=0\}\) in the second. In the horizontal case nonemptiness gives both heights exactly zero. For circular sections use the verified planar-annulus carrier for the axially illuminated round torus in round-torus-planar-annulus-and-support-nonattainment.md.

For the remaining vertical lower bound follow the complexified zero wall from its top along
\[
                       Z(q)=(R+i a\sinh q,0,b\cosh q),\qquad q\ge0 .
\]
Its real characteristic circle lies in \(x_1=R\) with lowest height \(b\cosh q-a\sinh q\ge c\). If \(h<c\), choose a compact smooth equivalent source below \(c\). Its fundamental kernels continue for all real source points with no collision along this path, starting on the analytic wall accessible from the upper far germ. The zero wall identity from purely imaginary \(q\) holds all along the path. But the squared complex distances have real part \(c^2e^{2q}/4+O(e^q)\) and imaginary part \(O(e^q)\), uniformly on the compact source. Every continued square root has modulus comparable to \(e^q\) and bounded imaginary part. The compact smooth volume source therefore contributes \(O(e^{-q})\), whereas the axial plane has modulus one. This precludes \(h<c\). The bottom ray proves the other height.

At \(h=c\) the same local construction at every interior point on this plane off the focal endpoint \((R,c)\) works, since each has \(\tau>0\) and the strict margin \(H_0>c\). Exterior and wall points were already treated. Thus obstruction can occur only on the focal circle. It must occur somewhere, and the upper germ is rotation invariant, so every point of that circle obstructs continuation. Likewise on the bottom plane. For comparing two axial rings their axes agree: the rotation Killing derivative of the second total for the first axis vanishes near infinity, hence throughout its fluid, and on its wall gives \((X\cdot N)\partial_NU=0\). The physical conormal cannot vanish on any open patch by Cauchy uniqueness, so the rotation flow preserves that body. Two parallel distinct axes would give a nonzero translation preserving a nonempty compact object by composing their half turns. This completes the proof.

