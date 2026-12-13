# Exact high-frequency one-plane identification of a fixed positively curved body among all smooth convex solids

## Statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Let \(A\) be **any fixed smooth convex original solid with everywhere positive principal curvatures**. There exists \(k_0(A)<\infty\) such that for every preassigned \(k\ge k_0(A)\) and every unit direction \(d\), equality of the single full complex columns of \(A\) and a convex original solid \(B\) implies \(A=B\). In particular the competitor may change with both parameters, has no prescribed chart sizes, curvature bound, derivative bounds, inradius or housing, and need not have positive principal curvatures everywhere. The reference need not be real analytic.

This is restricted to high frequencies for the fixed reference and convex competitors. The general three-dimensional CB problem remains open. The argument uses one illuminated patch and an integral estimate on the varying wall. There is no smooth convergence assumption on that wall.

## Proof

### Geometry near normal incidence

Assume contrary sequences \(k_j\to\infty,\ d_j\to d\) with different matching convex \(B_j\). Write \(h=1/k_j\) and \(p=\exp(i d_j\cdot x/h)\). By the appended illuminated support limit theorem, after passage to a subsequence the closed materials \(\bar B_j\) converge in Hausdorff distance to a convex compact \(K\) with interior and
\[
                           h_K(n)=h_A(n),\quad n\cdot d\le0 .
\]
Here subscripts on support functions designate bodies. Also, by the fixed-reference physical half-space result appended below, on any fixed cap of normals with \(n\cdot d<0\) bounded away from zero we have
\[
                              h_{B_j}(n)<h_A(n)                         \tag{1}
\]
for large \(j\). Only its fixed-body estimate and strict support consequence will be used. The exposed-contact proof for the equality case is included.

Use the vertical axis \(N=-d\). Write \(x=(z,r)\) with \(z\in\mathbb R^2,\ r=N\cdot x\) and choose transverse origin at the top of \(A\). On a fixed disk about zero the top walls are
\[
                   r=a(z)\quad(A),\qquad r=b(z)=b_j(z)\quad(B_j),
                \qquad b\to a\ \text{in }C^1,\qquad l=a-b>0 .          \tag{2}
\]
Indeed \(K\) has exactly the same supporting points for normals near \(N\) by differentiating the identical smooth support functions on that open set. Their projection covers a disk by positive curvature, and these are its upper graph. Convex convergence gives convergence of the top graphs locally uniformly in this disk: over compact subdisks the slopes are bounded by the common vertical size divided by clearance from the edge of the projected convex sets, and limits follow from Hausdorff convergence. Concavity and difference quotients give locally uniform convergence of gradients to that of the smooth limit. The graph patches are smooth since the vertical lines cross the interior. Apply (1) with the true normal at \((z,a(z))\) to get strict separation. Throughout, smaller fixed disks may be used. In particular
\[
                         \int |D_z^2 b|\,dz\le C                       \tag{3}
\]
on compact subdisks by concavity, the trace bound for a semidefinite matrix and integration of \(-\Delta b\) with a cutoff. No higher order estimate on \(b\) will be needed.

The vertical ray above each point of the top of \(A\) is in the unbounded common fluid. Thus \(U_{B_j}\) gives both the zero trace and the exact physical conormal of \(A\) there, by Rellich and continuation. Use the lit conormal expansion on this fixed cap, as in the physical half-space proof:
\[
     h p^{-1}\partial_{n_A}U_A
                 =2i d_j\cdot n_A + O(h)                              \tag{4}
\]
in \(C^1\) in surface coordinates, with the normal pointing out of the material. In particular this fixed cap of \(A\) is analytic. Indeed for just one large \(j\) each point has a neighborhood in \(G_{B_j}\) by (2); a real linear combination of the real and imaginary parts of its analytic total has nonzero normal derivative there. The implicit function theorem identifies the smooth wall locally with that analytic zero surface. We use compact subcaps of this same analytic patch from now on.

The estimates (2) of the appended support limit proof bound the \(L^2\) norms of \(U_{B_j},h\nabla U_{B_j}\) in a fixed housing. They also bound the \(L^2\) norms of \(h\partial_{\nu_B}U_{B_j}\) on the walls by the common interior ball after passing to the limit. Here \(\nu_B\) denotes the upper material normal. These bounds are for the individual physical solutions.

### A reflected wave in a two-sided fixed collar

Put \(\phi(x)=d_j\cdot x\). Construct its reflected eikonal \(\psi\) on a small fixed neighborhood of the cap by
\[
 \alpha=-d_j\cdot n_A(y)>0,\qquad e(y)=d_j+2\alpha n_A(y),\qquad
           x=y+t e(y),\qquad \psi(x)=\phi(y)+t .
\]
The map in \((y,t)\) is locally invertible with uniform bounds near the top, since \(e\cdot n_A=\alpha\) is bounded below. Shrink the chart to a uniform graph neighborhood. The relations \(e\cdot de=0\) and \(e\cdot dy=d_j\cdot dy\) give \(\nabla\psi=e(y)\). Take the positive transport amplitude
\[
                  2\nabla\psi\cdot\nabla m+m\Delta\psi=0,\qquad
                  m|_{t=0}=1 .
\]
This is the inverse square root of the ratio of the ray volume Jacobian at \(t\) to that at zero by differentiation of the flow. All functions here have uniformly bounded analytic extensions on fixed smaller complex charts by the analytic construction, compactness and \(d_j\to d\). At the central point and limiting incidence the transverse differential of the ray map at parameter \(t\) is \(I+2t\,D n_A\) on the tangent plane, and the derivative of the Jacobian ratio at zero is strictly positive. Thus \(m_t\) is strictly negative on a sufficiently small fixed two-sided ray neighborhood. In vertical coordinates on that neighborhood, after shrinking,
\[
             m(z,a(z)-u)-1\ge c u\qquad (0\le u\le u_0).             \tag{5}
\]
Indeed \(m=1\) on the top surface and the normal derivative there is \(m_t/\alpha<0\); its vertical derivative is uniformly negative.

Write
\[
            G=p-m e^{i\psi/h},\qquad P_h=h^2\Delta+1 .
\]
This function vanishes on \(A\)'s cap, \(P_hG=-h^2(\Delta m)e^{i\psi/h}\) and \(h\partial_{n_A}(U_A-G)=p\,O(h)\) there with the demodulated error \(O(h)\) in \(C^1\) by (4). From now on the gap in (2) lies in the fixed collar.

### Control of the trace by a signed stress integral

In the open region \(b(z)<r<a(z)\) put
\[
    v=U_{B_j}-G,\qquad q=h\partial_{\nu_B}v|_{r=b},\qquad
   Z(z)=(p^{-1}v)(z,b(z))=m(z,b(z))e^{i\theta(z)/h}-1 ,
\quad \theta(z)=(\psi-\phi)(z,b(z)).
\]
Use \(m\) without argument on the lower graph when clear. We have \(v=0,\ h\nabla v=O(h)\) on the upper graph and \(P_hv=O(h^2)\) throughout the gap. The \(L^2\) norms of \(v,h\nabla v\) there and of \(q\) on the bottom are bounded; the trace \(Z\) is bounded in absolute value. Also \(\nabla_z\theta=o(1)\) uniformly, since the phases coincide on the upper graph and (2) holds.

Choose a smooth nonnegative nondecreasing function \(\chi(r)\), zero up to a fixed level slightly below the top and one closer to the top. Choose that level above \(a\) on the lateral boundary of the chart, so all integrations below have no side term. This is possible by strict convexity. Let
\[
     T=\Re(h\nabla v\otimes h\nabla\bar v)
                         +\tfrac12(|v|^2-|h\nabla v|^2)I.
\]
The divergence is \(O(h)\) in \(L^1\) since it is \(\Re(P_h v\,\nabla\bar v)\). Pair with \(\chi N\). In the volume term \(T:D(\chi N)\) the gradient tensor contributes \(\chi' |h\partial_N v|^2\ge0\). The scalar part integrates to \(O(h)\): use
\[
       |v|^2-|h\nabla v|^2
        =\Re(\bar v P_h v)-h^2\operatorname{div}\Re(\bar v\nabla v),
\]
integrating against \(\chi'\), and use the bounds on \(q,v\) and the zero top trace. The top stress is \(O(h^2)\). The bottom has opposite orientation to the material normal, so the divergence identity gives
\[
                           \int_{r=b}\chi\,N\cdot T\nu_B\,dS\le C h .   \tag{6}
\]

Write \(g=h\nabla_{\partial B_j}v\). On the lower graph
\[
 N\cdot T\nu_B
      =\tfrac12(N\cdot\nu_B)(|q|^2+|Z|^2-|g|^2)
                               +\Re((N\cdot g)\bar q).
\]
Here \(|g|\le |(d_j)_{\rm tan}|\,|Z|+C|h\nabla_z Z|\) by the trace formula. By making the cap small, both \(N\) and \(-d_j\) are uniformly close to \(\nu_B\), so the preceding expression is bounded below by \(c(|q|^2+|Z|^2)-C|h\nabla_z Z|^2\), using the scalar Young inequality. Surface Jacobians are bounded above and below. With weight \(w(z)=\chi(b(z))\), (6) gives
\[
            \int w(|q|^2+|Z|^2)\,dz
                          \le C h+C\int w |h\nabla_z Z|^2\,dz .         \tag{7}
\]

For the last integral we use (3). Both \(\theta\) and the bottom restriction of \(m\) have bounded first derivatives and \(L^1\)-bounded second derivatives by the chain rule. Thus
\[
         h^2\Delta_z Z=-m e^{i\theta/h}|\nabla_z\theta|^2+E,
                           \qquad \|E\|_{L^1}\le C h .
\]
The weight is uniformly Lipschitz and compactly supported; \(|h\nabla_z Z|\) is uniformly bounded. Integration by parts gives
\[
 \int w|h\nabla_z Z|^2
    \le C h+C\int w |Z|\,|\nabla_z\theta|^2
    \le C h+o(1)\int w(|Z|^2+|h\nabla_z Z|^2).
\]
For the final inequality use \(\|\nabla_z\theta\|_\infty=o(1)\) once and \(|\nabla_z\theta|\le C(|h\nabla_z Z|+h)\) from differentiation of the trace the other time. Combining with (7) and absorbing, we obtain on a smaller fixed disk
\[
               \int (|q|^2+|Z|^2+|h\nabla_z Z|^2+l^2)\,dz\le C h ,    \tag{8}
\]
where \(c l\le m-1\le |Z|\) by (5). This estimate allows rapid changes of curvature on the varying wall.

### Two transported tests recover the first power of the gap

Choose a smooth nonnegative cutoff \(\eta(z)\) supported strictly in the last disk, one on a smaller disk. For each phase \(\xi=\phi,\psi\) take the conjugate test
\[
                  W_\xi=M_\xi e^{-i\xi/h},\qquad
       2\nabla\xi\cdot\nabla M_\xi+M_\xi\Delta\xi=0,\quad
                          M_\xi|_{r=a}=\eta .
\]
The two transports use opposite transverse directions but are available on the same small two-sided neighborhood. Their real amplitudes have uniform smooth bounds, \(P_h W_\xi=O(h^2)\) on real points, and in the depth \(o(1)\) of the gap both tests stay supported over the disk where (8) holds. Green's identity on the gap for \(v,W_\xi\), divided by \(h\), gives
\[
                \int_{r=b} W_\xi(q+i\nu_B\cdot\nabla\xi\,v)\,dS
                                     =O(h).                           \tag{9}
\]
Indeed the top term is \(O(h)\) by the known Cauchy error, volume terms by the two residual estimates and the \(L^2\) bound, and the amplitude derivative term at the bottom costs \(O(h)\).

On the lower graph \(M_\xi-\eta=O(l)\), and \(|e^{i\theta/h}-1|\le C |Z|\). Thus both \(W_\xi\) can be replaced by \(\eta\bar p\) in (9) at cost \(O(h)\) by (8) and Cauchy–Schwarz. Subtracting and taking the appropriate real component yields
\[
                     \int_{r=b}\eta\,\nu_B\cdot(\nabla\psi-d_j)
                                         \Re Z\,dS=O(h).
\]
The coefficient after \(\eta\) is positive and bounded below, by incidence near the normal. Since
\[
                  \Re Z=m-1-\tfrac m2 |e^{i\theta/h}-1|^2,
\]
(8) bounds the integrated last term by \(O(h)\). From (5) we conclude on a still smaller fixed disk \(D\)
\[
                               \int_D l(z)\,dz\le C h .              \tag{10}
\]
There is consequently a point \(z_j\) there with \(0<l(z_j)\le C_0 h\) for a fixed finite \(C_0\).

### The analytic continuation of the fixed physical field has no such zero

We justify the short continuation estimate including its uniformity for any fixed \(C_0\). Fix a compact subcap containing \(\bar D\) with room. In its fixed analytic spatial charts, \(U_A\) extends holomorphically to a fixed complex neighborhood with modulus at most \(\exp(C/h)\). One direct justification is to lift to the harmonic function \(e^{s/h}U_A(x)\) in four real variables on the outer side, with homogeneous Dirichlet data on the analytic product wall. On a fixed larger patch its local \(H^1\) norm is at most \(\exp(C/h)\) by (2) of the support limit proof. The local analytic boundary estimates for a fixed elliptic operator on a fixed analytic patch bound derivatives of order \(m'\) on smaller closed patches by \(C^{m'+1}m'!\) times this norm, with a fixed higher Sobolev norm on the larger patch also sufficient by ordinary local regularity. See Costabel, Dauge and Nicaise, *Weighted analytic regularity in polyhedra*, Part I, Chapter 2, §2.7, Theorem 2.7.1 and its local estimates, https://costabel.perso.math.cnrs.fr/publis/CoDaNi_Analytic_Part_I.pdf . Equivalently, the norm uniformity follows from qualitative boundary analyticity alone: on the Hilbert space of \(H^1\) functions harmonic on the larger patch with zero trace on its analytic face, the closed sets with all derivative suprema on the smaller closed patch bounded by \(m^{j'+1}j'!\) at orders \(j'\ge0\), \(m\) positive integral, cover the space. They are closed by fixed-order local regularity. Baire, subtraction and scaling give the indicated operator bounds. Taylor expansion gives the claimed uniform neighborhood, shrinking once for derivatives.

On the upper surface let
\[
             c_h(z)=\frac{h\bar p\,\partial_{n_A}U_A}
                              {h\bar p\,\partial_{n_A}G}-1 .
\]
In complex coordinates \(\bar p\) here is the continuation \(e^{-i\phi/h}\). The denominator is \(2i d_j\cdot n_A-h\partial_{n_A}m\). It is uniformly bounded away from zero in a fixed sufficiently small complex neighborhood. The real \(C^1\) norm of \(c_h\) is \(O(h)\) by (4), and \(c_h\) and its first derivatives satisfy the complex exponential bound above. For every fixed \(L\), its first derivatives remain \(O_L(h)\) at complex distance at most \(Lh\) from the smaller real patch. Indeed apply the two-constants inequality on a fixed half-disk in the real direction of the imaginary displacement, centered at the real part. The harmonic measure of the semicircle at distance \(\le Lh\) above the center is \(O_L(h)\), by reflection of that harmonic measure across the diameter near the center. Interpolating the real bound \(C h\) and the complex bound \(\exp(C/h)\) gives the stated estimate. In particular
\[
                        c_h(z)-c_h(z_j)=O_L(h^2)
                    \qquad (|z-z_j|\le L h) .                         \tag{11}
\]

Use flattened scaled coordinates \(z=z_j+h X,\ r=a(z)+h Y\) and the function
\[
                         E_h=U_A-(1+c_h(z_j))G .
\]
Its trace is zero on \(Y=0\), and its first \(Y\)-derivative there is \(O_L(h^2)\) in each fixed complex polydisk of radius \(L\) in \(X\) by (11), since the two gradients on the top are normal and the plane factor is bounded on the scaled disk. The equation \(P_h E_h=-(1+c_h(z_j))P_hG\) has right side \(O_L(h^2)\) on each fixed complex polydisk in the scaled variables, by analyticity of the phases, their reality at the center and bounded first derivatives. After solving for \(\partial_Y^2 E_h\), all remaining derivatives have order at most two with at most one \(Y\)-derivative. Their coefficients and the zeroth-order coefficient are bounded on each such polydisk by an absolute chart constant independent of \(L\) once \(h\) is sufficiently small depending on \(L\). This follows by replacing \(h\partial_{z_i}\) by \(\partial_{X_i}-a_{z_i}\partial_Y\), \(h\partial_r\) by \(\partial_Y\), and using \(1+|\nabla a|^2\) as the nonzero real coefficient of the pure second derivative, continued bilinearly.

Here are details of the scaled Cauchy estimate to account for potentially large \(C_0\). Use a coefficientwise positive majorant
\[
      V=M h^2(1-S)^{-m_0},\qquad
                  S=(X_1+X_2+K_1Y)/R_1 .
\]
Choose \(K_1\ge1\) large depending only on the chart coefficient bounds, then \(R_1>4K_1(C_0+1)\), and an integer \(m_0\ge R_1+1\). Use coefficient bounds from the polydisk with radius \(2R_1\), so each coefficient function is majorized by a chart constant times \(1/(1-S/2)\) by Cauchy estimates, with the source bounded in this form by \(C_{R_1}h^2\). For each derivative of \(V\) the geometric multiplier costs at most two coefficientwise, since the coefficients as a univariate series in \(S\) are nondecreasing. We have \(V_{YY}=K_1^2 V_{X_1 X_1}\); the other derivatives on the right are bounded by \(K_1 V_{X_1 X_1}\) including lower orders by \(m_0\ge R_1+1\). Choose \(K_1\) to dominate their finite sum with room, and \(M\) large for the source and the initial estimates. Induction on the \(Y\)-power now proves majorization of the Taylor series. Along \(X=0,\ -C_0\le Y\le0\) the first \(Y\)-derivative is therefore \(O_{C_0}(h^2)\), and \(E_h=0\) at \(Y=0\).

It follows for \(0<u\le C_0 h\) on this vertical segment that
\[
 \big|U_A(z_j,a(z_j)-u)\big|
      \ \ge\ (1-O(h))|G(z_j,a(z_j)-u)|-O(h u)
      \ \ge\ (1-O(h))c u-O(h u)>0 ,
\]
using (5) and the reverse triangle inequality for the two unit phases on real points. But this analytic continuation is the true \(U_{B_j}\) in the open vertical gap by equality from above and unique continuation. Its limit at \(u=l(z_j)\) must vanish by the true trace on \(B_j\), contradicting (10). This proves the theorem.

### Included proofs and scope of use

The fixed-reference argument below is used through its strict support consequence only, including the illuminated conormal estimate. The following exposed-contact dependency supplies the assertion about tangential support contact. The last part includes the proof for arbitrary Hausdorff limits of convex competitors, with its housing argument.
