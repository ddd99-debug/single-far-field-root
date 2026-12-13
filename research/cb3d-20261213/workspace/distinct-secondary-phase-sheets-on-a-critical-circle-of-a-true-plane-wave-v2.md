# Pairwise distinct secondary real phase sheets on a genuine critical wall circle

## Statement

For each fixed \(k>0,\ d\in S^2\) there is a smooth original sound-soft solid torus for which the true coefficient-one plane field has a complete circle of critical zeros on a spherical wall patch. Its conormal has a simple meridional zero on that circle. Write \(q_\vartheta\ne0\) for the meridional derivative at the critical circle. Every phase \(\phi\) satisfying \(\Re(e^{-i\phi}q_\vartheta)\ne0\) has an additional real analytic nodal surface germ meeting the physical wall at a right angle along the whole circle. This derivative test covers all phases modulo \(\pi\) except the unique line on which it vanishes. The higher-order real nodal branches of that remaining phase are left unspecified. **No two different phases modulo \(\pi\) with these germs have the same secondary germ.** The complex zero set close enough to this circle consequently contains just the physical wall in the two-sided analytic continuation. The complete FF4 of the solid determines it against all original competitors, with arbitrary topology and no housing assumption. In particular a common critical circle with the correct crossing angle and real nodal sheets for independent phases can fail the local complex crossing condition itself.

The terms of order four in the disk radius in the normalized interior field distinguish the secondary sheets. All observations and the constructed smooth body concern the original one plane. The two polar test kernels in the proof are real interior Poisson kernels, not additional experiments.

## Proof

We use the fully stated and proved two-window construction and rational polar-pressure inequalities in the appendix. Work in its unit-radius spherical geometry, \(t\in I=[18/25,39/50]\), \(1/5\le\lambda\le7/10\). The physical radii of the two disk openings in these coordinates are \(h_N=\epsilon,\ h_S=\epsilon\lambda^{1/3}\). The material for a fixed positive thickness has its inward equatorial face at \(r=1-\delta\). The reference screen field has interior trace \(w=w_N+w_S\) supported on the disks and \(\|w\|_1=O(\epsilon^3)\). It is axisymmetric, including on each disk. Choose \(\epsilon_j\downarrow0\), and take the positive thickness at each \(j\) as small as desired **uniformly before** the degree argument selecting \(t_j,\lambda_j\) at an actual pressure zero. Besides the estimates of the appendix we can make the actual and screen totals, and inward equatorial derivatives, differ by \(o(\epsilon_j^9)\) in any fixed smooth norm on closed equatorial meridian collars, including the parts inside the ball. When comparing from inside, pull the finite field back by the radial map \(x\mapsto(1-\delta)x\) in the fixed unit ball. On the boundary patch compare radial derivatives of the pulled-back field, so its vanishing at the chosen zero is exact. The stated accuracy follows from the uniform fixed-\(\epsilon\) convergence on compact parameter rectangles in the appendix and ordinary interior/boundary estimates. In particular we can impose this accuracy in \(C^3\) on a fixed angular band about the equator with \(1/2\le r\le1\), as well as on the exterior testing sphere. The two fields vanish on the equatorial face. Division by \(1-r\) preserves the required \(C^1\) accuracy there by integrating the radial derivative. We retain the uniform far bound and the global single-realizer conclusion of the appendix.

### Complex second moments on the individual apertures

Use \(L=N_t^{\rm int}-N_t^{\rm ext,+}\) from the disk equation. Write \(L_{\mathbb R}\) for its real kernel part. Its restriction to real data is real symmetric, has positive principal symbol \(2|\xi|\), and its imaginary kernel is smooth (the two radiation choices have the same local real singular kernel, or use the Green far-field identity for the imaginary DtN part). The interior DtN is real and symmetric below the first eigenvalue. Compress \(L_{\mathbb R}\) to the zero-extended trace space of a single disk of radius \(h\) centered at \(p=N\) or \(S\); denote its inverse by \(S_h\). The Gårding estimate and small-support Sobolev estimate of the appendix give coercivity there and \(\|S_h f\|_1\le Ch^3\|f\|_\infty\), uniformly in \(t\). On each disk the true trace solves exactly
\[
   w_p=S_h f_p,\qquad
   f_p=g_t-L_{p,-p}w_{-p}-i(\Im L)_{p,p}w_p .
\]
The off-diagonal kernel between the two distinct polar neighborhoods and the same-disk imaginary kernel are smooth, uniformly in \(t\). Thus on a fixed neighborhood of \(p\), \(f_p-g_t=O(\epsilon^3)\) in every fixed smooth norm, by the trace \(L^1\) bound. Rotation invariance and smoothness give, in the polar distance \(\alpha\) from this pole,
\[
 f_p(\alpha)/f_p(0)=1+\beta_p\alpha^2+\alpha^4R_p(\alpha),\qquad
 \beta_p-\frac{g_{t,p,2}}{g_t(p)}=O(\epsilon^3),
\]
where \(g_{t,p,2}\) is the coefficient of \(\alpha^2\) in \(g_t\). All remainders are uniformly bounded; the polar values stay separated from zero.

In addition to (2) of the appendix the actual sphere pressures satisfy
\[
 \chi_N(t):=\Im(g_{t,N,2}/g_t(N))<-9/10,\qquad
 \chi_S(t):=\Im(g_{t,S,2}/g_t(S))>2/5                               \tag{1}
\]
throughout \(I\). In the Legendre expansion of \(g_t\), the coefficient of \(\alpha^2\) at the pole is obtained by multiplying each polar term by \(-\ell(\ell+1)/4\). This is the Taylor formula for \(P_\ell(\pm\cos\alpha)\). The appended certify_polar_pressure_phase_curvature.py verifies (1) by rational interval arithmetic with the same spherical Hankel recurrence. For terms \(\ell\ge14\) the real-part lower bound \(10^{13}2^{\ell-14}\) for \(H_\ell\) from the appendix applies. The *upper bounds* on consecutive curvature terms then have ratio \((2\ell+3)(\ell+2)/(2(2\ell+1)\ell)\le (31/29)(16/14)/2<2/3\). This yields the stated all-mode enclosure, also sufficient for the undifferentiated sums.

Let \(K(\alpha)\) be the azimuthal average on the polar ring of radius \(\alpha\) of the interior outgoing-in-radius conormal Poisson kernel evaluated at the equatorial point on the unit sphere. Here “outgoing-in-radius” denotes solely the outward unit normal of the bounded ball in this real kernel. Reflection makes \(K(\alpha)\) the same at the two poles. It is real and smooth there, \(K(0)<0\). Define
\[
 A_p=\int_{O_p}K(\alpha)w_p\,dS,\qquad
 \mu_p[T]= A_p^{-1}\int_{O_p} K(\alpha)T(\alpha)w_p\,dS .
\]
The leading disk limit gives \(|A_p|\asymp\epsilon^3\), uniformly, since both weights and polar pressures stay bounded away from zero. The screen conormal at the equator is \(A_N+A_S\), so the exact actual zero and the thickness choice give \(A_N+A_S=o(\epsilon^9)\).

For real smooth even \(T(\alpha)=T_0+T_2\alpha^2+O(\alpha^4)\) in a compact smooth family the means satisfy
\[
 \Re\mu_p[T]=T_0+O(h^2),\qquad
 \Im\mu_p[T]= h^4 c_0\,\chi_p(t) T_2 +o(h^4),                       \tag{2}
\]
uniformly also on convergent parameter sequences. We give the calculation to keep the complex phase and the smoothing terms separate. Put
\[
 M_{mn}=\langle |y|^{2m},S_*|y|^{2n}\rangle_{B_1},\quad m,n=0,1,
 \qquad S_*=(2|D_y|)^{-1}_{B_1},
 \qquad c_0=\frac{M_{11}M_{00}-M_{10}^2}{M_{00}^2}>0 .
\]
Here \(S_*\) is the positive real inverse tested in the zero-extension trace space of the unit disk. Strict positivity of its Gram determinant follows because \(1\) and \(|y|^2\) are linearly independent as functionals on that space. The one-disk blow-up proof in the appendix gives
\[
 h^{-3-2m-2n}\int\alpha^{2m}S_h(\alpha^{2n})\,dS\longrightarrow M_{mn}.
\]
Indeed the geodesic coordinate rescaling sends \(\alpha/h\) exactly to \(|y|\) on the unit disk, and its weak limit with polynomial right-hand side is the same coercive disk operator. The estimates are uniform under \(t\) in \(I\).

Remove the scalar \(f_p(0)\) from both numerator and denominator. Set \(D_0=\int K S_h1,\ D_1=\int K S_h(\alpha^2)\), \(N_0=\int K(T-T_0)S_h1,\ N_1=\int K(T-T_0)S_h(\alpha^2)\). These numbers are real; \(D_0\asymp h^3\) in absolute value, \(D_1,N_0=O(h^5)\) and \(N_1=O(h^7)\). In \(\mu_p[T]-T_0\) the numerator is \(N_0+\beta_p N_1+O(h^9)\) and the denominator is \(D_0+\beta_p D_1+O(h^7)\). The remainders use the above \(L^\infty\)-to-\(L^1\) bound. Its imaginary part equals
\[
       \Im\beta_p\,\big(N_1/D_0-N_0D_1/D_0^2\big)+O(h^6).
\]
The disk limits, \(K(\alpha)=K(0)+O(\alpha^2)\) and the coefficient \(T_2\) now give (2). In particular no rate of convergence of the real disk inverse beyond its leading limit is being used.

### The secondary real surface and its complementary phase

Use the northern and southern interior Poisson kernels of the unit ball, and write
\[
 T_p(x,\alpha)=
   \frac{\operatorname{avg}_\varphi P_t(x,\omega_p(\alpha,\varphi))}
        {(1-r)K(\alpha)},\qquad x=(r,\vartheta)
\]
in axisymmetric meridian variables near the equator \(1/2\le r\le1\). Division by \(1-r\) extends smoothly up to the boundary in this band, since the poles are far from the band and the Poisson kernel has zero trace there. The same is true of meridional derivatives. All quantities in this test are real. If \(\mathcal V_j\) denotes the **actual** interior physical field pulled back as above and divided by \((1-r)A_N\), then
\[
 \mathcal V_j(x)=\mu_N[T_N(x,\cdot)]-\mu_S[T_S(x,\cdot)]+o(\epsilon_j^4)
\]
uniformly in the band, also with one meridian derivative. Indeed one uses the exact interior Poisson representation of the screen solution and \(A_S/A_N=-1+o(\epsilon_j^6)\). The thickness errors after division by \(A_N\) are \(o(\epsilon_j^6)\).

Its real part is uniformly \(O(\epsilon_j^2)\)-close in \(C^1\) there to
\[
 B_t(x)=\frac{P_t(x,N)-P_t(x,S)}{(1-r)K(0)} .
\]
This function vanishes at the equator and its meridional derivative there is bounded away from zero on \(1/2\le r\le1\), uniformly for \(t\in I\). For \(r<1\) this follows by the boundary point lemma on the flat plane for the positive northern half-ball kernel; at \(r=1\) it follows from the mixed derivative in the appendix. Thus the real zero of \(\mathcal V_j\) near the equator is a unique graph \(\vartheta_j(r)=\pi/2+O(\epsilon_j^2)\) through the equatorial wall point for \(1/2\le r\le1\). The graph is real analytic, including near the spherical face by the local analytic Dirichlet continuation. Its underlying real quadrature depends on the harmless constant phase of \(A_N\).

Suppose infinitely many of the chosen smooth bodies had a second coincident germ for two independent real phases. Both quadratures would vanish there, hence so would the complex total. The germ would lie on the above unique secondary real graph; in the full rotation-symmetric local chart it is that graph. By real analyticity the imaginary part of \(\mathcal V_j(r,\vartheta_j(r))\) would then vanish on the entire radial interval, including its interior. Pass to a subsequence \(t_j\to t_*,\lambda_j\to\lambda_*\). Apply (2), use reflection symmetry \(T_{N,2}(r,\pi/2)=T_{S,2}(r,\pi/2)\) for the coefficients in \(\alpha\), and use \(\vartheta_j(r)\to\pi/2\). Dividing the complementary phase by \(\epsilon_j^4\) gives on each \(1/2<r<1\)
\[
 0=c_0\big(\chi_N(t_*)-\lambda_*^{4/3}\chi_S(t_*)\big)
                         T_{N,2}(r,\pi/2;t_*).                        \tag{3}
\]
The coefficient before \(T_{N,2}\) is nonzero by (1).

This last test cannot vanish identically on the radial interval. The angular second coefficient of the circle average of a smooth sphere function about its pole is one fourth of its spherical Laplacian there, by the geodesic Taylor expansion and circle averaging. Hence identical vanishing of \(T_{N,2}\) gives, by real analyticity on the open equatorial radius, for every \(0<r<1\),
\[
  (\Delta_{p,S^2} P_{t_*})(r,\pi/2;N)
              = c\,P_{t_*}(r,\pi/2;N),\qquad c=4K_2/K(0),
\]
where \(K_2\) is the second coefficient of \(K\). At the center \(P_{t_*}(0,p)\) is independent of \(p\) and positive, so \(c=0\). In the spherical harmonic expansion of this ball Poisson kernel, its degree-two term on this radius is \(5j_2(t_*r)P_2(0)/(4\pi j_2(t_*))\). All denominators are nonzero by the subcritical Dirichlet gap. Taking \(\Delta_{p,S^2}\) kills the constant term, the odd degrees are zero on the equatorial radius, and the degree-two term contributes a nonzero coefficient of \(r^2\) since \(P_2(0)=-1/2\). Terms of higher even degrees vanish to order at least four at the center. This contradicts (3).

It follows that all sufficiently late true bodies in this construction have distinct secondary germs for any two independent phases admitting them. Moreover the normalized complex quotient by its radial wall factor has a nondegenerate real zero graph near the critical circle. The analytic imaginary part restricted to that graph is an axisymmetric function of the single radial variable, vanishes at the wall, and is nonidentically zero by the same argument. Its zeros are isolated; in a sufficiently small two-sided neighborhood the only zero of that quotient on the real graph is the circle itself. Multiplication back by \(1-r\) gives precisely the physical wall as complex zero set in this neighborhood, including the analytic continuation through it. Scaling to the preassigned \(k,d\) and the unrestricted uniqueness follow from the appendix.

