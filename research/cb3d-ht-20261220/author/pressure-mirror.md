# A high azimuthal projection at a transverse mirror circle

The original CB problem fixes any \(k>0\), unit \(d\), and the sole incident \(e^{ikd\cdot x}\) with coefficient one. It asks whether the full complex far field distinguishes the bounded connected smooth sound-soft materials with complete connected embedded one-sided boundary and connected own exterior. This author result treats the half-turn experiment at a large mirror circle. It excludes a class allowing both the actual smooth materials and their **inner envelope** to break axial symmetry. It does not prove uniqueness for general mirror crossings.

The subsequent argument in [pressure-mirror-band.md](pressure-mirror-band.md) removes the finite order approximation for fixed smooth shapes by retaining the neighboring angular modes. The estimates (M2), (M6), and (M7) below are used there.

## 1. A physical exclusion with finite order agreement at the circle

Use \(d=e_3\). Let \(M(x,y,z)=(-x,y,z)\), and assume the legal smooth radial graph \(A\) is invariant under \(y\mapsto-y\). Then the half-turn mate \(B=RA\) equals \(MA\). Write \(C=A\cap B\). We assume the graph labels have fixed order in each half-space, \(A\) being smaller on \(x>0\). In particular the common exterior is connected and the two own exteriors cover \(G_C\). The proof applies also with \(B=MA\) directly, without the extra symmetry, if equality of these two physical fields is being tested. The coordinates may be rotated and scaled so the candidate seam circle has radius one. With physical radius \(R_0\), put \(K=kR_0\), so the scaled incident plane is exactly \(e^{iKz}\). Let
\[
           \rho=(y^2+z^2)^{1/2},\quad z=\rho\cos\phi,\quad
           y=\rho\sin\phi,\qquad r=(x^2+\rho^2)^{1/2}.
\]
The angular variable in this proof is about the **mirror normal** \(x\), perpendicular to the prescribed incident direction.

Assume the following uniform geometry, in scaled coordinates.

* The smaller envelope satisfies \(\bar C\subset\bar B_1(0)\). The walls meet along \(x=0,\rho=1\).
* In a fixed neighborhood \(|x|<d_0,\ |\rho-1|<d_0\) of this circle, \(A\) is \(\rho<f(x,\phi)\), with \(f(0,\phi)=1\), the own-wall graph uniformly \(C^2\), and \(f_x(0,\phi)\le-b<0\). Fix an upper bound \(B_0\) for the \(C^2\) norm. The mate has graph \(f(-x,\phi)\). By shrinking the fixed neighborhood, \(C\) has graph \(f(|x|,\phi)\) there.
* For positive \(x\) in that neighborhood there is a real \(C^2\) profile \(g\) with the same bounds, \(g(0)=1,\ g'(0)\le-b\), and
\[
                |f(x,\phi)-g(x)|\le D_0 x^n                             \tag{M1}
\]
uniformly in \(\phi\), for a fixed finite \(D_0\).

**Theorem.** There exists a finite integer \(n_0\), depending on the uniform local angle and graph bounds, such that for \(n\ge n_0\) in (M1) and \(K\) sufficiently large in terms of the fixed constants the two **actual** full far fields differ. Equivalently, in the half-turn setting, some odd azimuthal order about the incident axis is present. Agreement of the inner graph jets through order \(n_0-1\) with a surface of revolution, with a uniform Taylor remainder of order \(n_0\), suffices. The theorem makes no assertion under merely approximate matching of the two far fields.

In fact the rotational approximation is only used in an inner band of width \(O((\log K/K)^{2/3})\) in the coordinate \(x\). One may use a bound \(D_0 K^{-A_0}\) there instead of (M1), for sufficiently large fixed \(A_0\), as described in §7. There is no global rotation hypothesis on either envelope. The uniform \(C^2\) assumption on the smooth own graph near the meeting circle is used to convert a small height error to a small true-field error. No control of wall derivatives far from that circle is needed. In particular, the outer positive-\(x\) cap of \(B\) is free to depart from the rotational profile, subject to the stated smooth meeting, ordering and legality.

If the entire core were rotational, a factorial azimuthal far-field estimate and a historical rotation criterion, as discussed in P203, would be relevant. The theorem here does not infer a factorial global array. It uses **one** integer \(m\) just above the scaled frequency, and it admits arbitrary angular changes outside the required local region. The nonzero incoming coefficient of that mode comes from the one fixed plane itself.

## 2. Consequences of a hypothetical match

Suppose equality holds. By exterior uniqueness and connectedness the two totals agree in the common exterior. Their restrictions thus define a solution \(U\) on \(G_C\), equal to the true exterior total of the star-shaped Lipschitz core. Indeed both own walls have zero Dirichlet trace and their smooth one-sided jets agree at the seam by approaching through the exterior wedge. The solution is locally \(H^1\) up to the core and has the required radiation. It is even in \(x\) by reflection covariance, though the proof will use the stronger fact that it is made of two genuine smooth own fields. Nothing is extended by continuation through an obstacle. Write \(v=U-e^{iKz}\), outgoing in \(G_C\).

We record uniform polynomial bounds for this glued field. For \(K\ge1\),
\[
             \|U\|_{L^2(G_C\cap B_4)}
                 + K^{-1}\|\nabla U\|_{L^2(G_C\cap B_4)}
                                      \le C_1,\qquad
             \sup_{G_C\cap B_2}|U|\le C_1 K^2.                       \tag{M2}
\]
Take an incident cutoff \(\chi\) one on \(B_4\), zero outside \(B_5\), and put \(z_0=U-(1-\chi)e^{iKz}\). This is outgoing, zero on the wall, and \((\Delta+K^2)z_0=F_0\) is supported in \(B_5\) with \(\|F_0\|_2\le C K\). For clarity, set
\[
  \mathcal M z_0=X\cdot\nabla z_0+(1-iK\max(|X|,6))z_0 .
\]
The divergence of \(2\Re(\overline{\mathcal M z_0}\nabla z_0)+X(K^2|z_0|^2-|\nabla z_0|^2)\) is
\(2\Re(\overline{\mathcal M z_0}F_0)\) plus \(|\nabla z_0|^2+K^2|z_0|^2\) inside radius six and \(|\nabla z_0-iK\hat X z_0|^2\) outside. Direct differentiation gives the identity. The flux tends to zero at infinity by the three-dimensional outgoing expansion. On the inner boundary the flux out of the fluid is \(-(X\cdot\nu_C)|\partial_{\nu_C} z_0|^2\le0\) by star shape. The two smooth true fields have bounded first derivatives near the seam at each fixed geometry, so truncating a small tube about the seam gives a vanishing extra flux without any uniform estimate on those derivatives. Cauchy–Schwarz gives the first part of (M2).

For the second part extend the solution by zero. In the sense of distributions
\(-\Delta |U|\le K^2|U|\) locally, by testing with the derivative of a smooth convex approximation to the modulus with zero derivative at zero. Equivalently apply this to both signs of the real projections and average over phases. A local Newton potential of \(K^2|U|\) on a fixed ball is bounded by \(C K^2\) using local square integrability of the three-dimensional kernel and (M2). Subtract that potential to get a subharmonic function, then use the mean-value bound. This proves (M2).

The specific smooth-wall input we will need is
\[
                |U(X)|\le C K^3 \operatorname{dist}(X,\partial A)
                                                                      \tag{M3}
\]
for points near the seam in \(G_A\), and likewise with \(B\) in \(G_B\). This follows without high-order surface estimates. Both own walls have uniform tangent material balls of small fixed radius near the circle by the graph hypothesis. At a closest point use a smaller tangent ball of radius \(1/K\) inside the material and the annulus from radius \(1/K\) to \(2/K\) about its centre. The modulus is a subsolution with \(-\Delta |U_A|\le K^2\sup |U_A|\) in the fluid. Compare with the radial solution having that constant right side, inner value zero and outer value \(\sup |U_A|\), taking the supremum on a slightly larger fixed neighborhood. It is nonnegative and its radial derivative is bounded by \(C K\sup|U_A|\) by scaling the elementary radial equation. The own Dirichlet condition takes care of the additional wall pieces in the annulus. For distances at least \(1/K\) the estimate is immediate. Use the glued field in the fixed neighborhood to bound this supremum by (M2).

## 3. One angular order and two exponential rates

Take a large fixed \(L\) and use
\[
 \begin{split}
       h&=(L\log K/K)^{2/3},& m&=\lceil K(1+h)\rceil,&
       \mu&=m/K,& T&=1+0.99h,\\
       p_*(t)&=\sqrt{\mu^2/t^2-1},&
       \Psi(t)&=\int_t^\mu p_*(a)\,da,&
       E&=\Psi(1),& S&=K E .
 \end{split}                                                        \tag{M4}
\]
Here \(p_*\) and \(\Psi\) are only used at \(0<t<\mu\). Uniformly for fixed bounded \(c\le0.99\) one has
\[
        \Psi(1+c h)\sim \frac{2\sqrt2}{3}(1-c)^{3/2} h^{3/2}.
\]
This follows by scaling the integral and \((\mu-1)/h\to1\). Thus \(S\sim (2\sqrt2/3)L\log K\), \(\Psi(T)/E\to10^{-3}\), and \(\Psi(1-3h)/E\to8\). Polynomial losses \(K^j\) of any of the fixed orders below can be absorbed in \(e^{0.02S}\) by first fixing \(L\) sufficiently large. One can for example choose \(L=10^4\) for losses through \(K^{20}\). Constants independent of \(K\) can then be absorbed for sufficiently large \(K\). All the later geometric choices are independent of the order \(n\) in (M1) except for how large \(K\) must be.

Where an entire angular circle lies in the fluid set define
\[
       V(x,\rho)=\Re\left(\frac{i^{-m}}{2\pi}
                      \int_0^{2\pi} U(x,\rho,\phi)e^{-im\phi}\,d\phi\right).
\]
In an open region of such circles,
\[
        \mathcal L V=0,\qquad
        \mathcal L=\partial_x^2+\partial_\rho^2+\rho^{-1}\partial_\rho
                                                +K^2-m^2/\rho^2.       \tag{M5}
\]
The potential is negative for \(0<\rho\le T\). The incident part of \(V\) is exactly \(J_m(K\rho)\). We need two estimates, of which the second holds without **any** symmetry of \(C\).

**Incident lower bound.** Uniformly for \(1-3h\le \rho\le T\),
\[
        J_m(K\rho)\asymp (K\sqrt h)^{-1/2}\, e^{-K\Psi(\rho)} >0 .
                                                                     \tag{M6}
\]
For a direct proof put \(t=K\rho,\ \cosh u=m/t,\ H=t\sinh u\). The Fourier coefficient of the prescribed exponential gives
\(J_m(t)=(2\pi)^{-1}\int_{-\pi}^{\pi}\exp(i(m\vartheta-t\sin\vartheta))\,d\vartheta\).
Translate the contour by \(iu\), cancelling the two vertical edges by periodicity. Then
\[
     J_m(t)=\frac{e^{-K\Psi(\rho)}}{2\pi}
         \int_{-\pi}^{\pi}e^{-H(1-\cos\vartheta)}
                                e^{im(\vartheta-\sin\vartheta)}\,d\vartheta .
\]
The exponent follows from \(K\Psi(\rho)=m u-H\), by differentiation and equality at \(\rho=\mu\). Here \(H=\sqrt{m^2-t^2}\asymp K\sqrt h\). The integral without the last oscillation is comparable to \(H^{-1/2}\) by Gaussian bounds. The imaginary part cancels, and the error in the real part is at most \(C m^2 H^{-7/2}\) by the cubic bound on \(\vartheta-\sin\vartheta\). Its relative size is \(O(1/(K h^{3/2}))=o(1)\). Also \(J_m(t)\) is strictly increasing for \(0<t<m\), since it begins as \((t/2)^m/m!\) and the Bessel equation gives \((t J_m')'=(m^2/t-t)J_m\).

**Outgoing upper bound at \(r=T\).** On that sphere, for the same angular order,
\[
          \left|\frac1{2\pi}\int_0^{2\pi}v(x,\rho,\phi)e^{-im\phi}\,d\phi\right|
                              \le K^{10} e^{-0.90 S}                  \tag{M7}
\]
for all sufficiently large \(K\). To check this, the outgoing expansion on \(r>1\) has radial factors proportional to \(h_\ell^{(1)}(Kr)\) and angular degrees \(\ell\ge m\) in the indicated order. Its limiting \(L^2\) trace at \(r=1\) has norm \(O(K^2)\) by (M2) and continuity of the glued field from the exterior, including zero at contacts. The following argument gives the actual decay of each radial multiplier.

For \(u_\ell(r)=r h_\ell^{(1)}(Kr)\), the modulus \(b(r)=|u_\ell(r)|\) is nonincreasing. For completeness the normalized outgoing radial solution in \(t=Kr\) equals a constant times \(e^{it}\) times a polynomial of degree \(\ell\) in \(1/t\), with successive terms alternating real and pure imaginary, by substitution into \(u''=(\ell(\ell+1)/t^2-1)u\). Its squared modulus normalized to tend to one is \(\sum_{j=0}^\ell c_j t^{-2j}\) with \(c_0=1\). Differentiating the squared modulus three times gives \(W'''=4Q W'+2Q' W\), \(Q=\ell(\ell+1)/t^2-1\), whence
\[
        c_{j+1}=\frac{2j+1}{2j+2}\big(\ell(\ell+1)-j(j+1)\big)c_j .
\]
Thus every coefficient is positive. In particular the modulus never vanishes. Its second derivative satisfies
\[
   b''(r)\ge (\ell(\ell+1)/r^2-K^2)b(r)\ge K^2p_*(r)^2 b(r),
                                                \qquad 1\le r\le T .
\]
The extra term in differentiating a complex modulus is nonnegative. On each of a fixed large number \(J\) of equal subintervals \([r_{i-1},r_i]\) of \([1,T]\), integrate the inequality backwards with the constant lower coefficient \(K^2p_*(r_i)^2\), using \(b'(r_i)\le0\). This gives the factor \(\cosh(Kp_*(r_i)(r_i-r_{i-1}))\) as a lower bound for the ratio of the left value to the right value. The right-endpoint lower sum of \(p_*\) differs from its integral by at most \((T-1)p_*(1)/J\). Choose \(J\) fixed so the sum is at least \(0.96 E\) at large \(K\). The product thus gives \(b(T)/b(1)\le2^J e^{-0.96 S}\).

For \(\ell>2m\) use instead the constant lower coefficient \(c\ell^2\) throughout to bound the ratio by \(2e^{-c'\ell h}\). Sum the first range by the angular addition bound \(\sqrt{(2\ell+1)/(4\pi)}\) and Cauchy–Schwarz in the boundary trace. The later range costs only polynomial factors in \(K,h^{-1}\) times \(e^{-c''K h}\), with \(K h/S\to\infty\). This proves (M7), with the displayed polynomial allowance. In particular it would be incorrect to presume angular separation of the direct scattering problem on the full nonsymmetric core. Only its outgoing expansion **outside** the enclosing ball was used here.

## 4. Artificial rotation in a thin region

In the lens \(r<T,\ \rho>\rho_0=1-3h\) one has \(|x|=O(\sqrt h)\), so the local core graph is valid throughout for large \(K\). Use the artificial rotational profile
\[
           g_+(x)=g(|x|)+D_0|x|^n .
\]
Taking \(n\ge3\), the added term and its first two one-sided derivatives tend uniformly to zero on this lens. Near the seam \(g_+\le1-b|x|/2\). The region
\[
            \mathcal D=\{r<T,\ \rho>\rho_0,\ \rho>g_+(x)\}
\]
in the meridian consists of complete true fluid circles. Its artificial inner wall satisfies \(|x|\le6h/b\) wherever present. There \(\rho-g_{\rm actual}\le 2D_0 |x|^n\) with \(g_{\rm actual}=f(|x|,\phi)\), uniformly over the entire circle. By (M3) for \(x>0\) on the \(A\) side and \(x<0\) on the \(B\) side,
\[
                   |V|\le M_0=C_n K^3 h^n
                                       \quad\text{on }\rho=g_+(x).     \tag{M8}
\]
At the apex use continuity. Increasing \(C_n\) if necessary ensures \(\sqrt\rho\,|V|\le M_0\) on that part as well. We will choose \(n\) so large that \(M_0\) is smaller than the negative error terms below by any needed fixed power.

On \(\mathcal D\) define the nonnegative comparison terms
\[
 \begin{split}
       B_+(\rho)&=[J_m(K\rho)-J_m(K)]_+,\\
       B_T(r)&=K^{10}e^{-0.90S}
                           \exp\big(-0.90K[\Psi(r)-\Psi(T)]\big),\\
       B_i(\rho)&=C_1 K^2
                           \exp\big(-0.90K[\Psi(\rho_0)-\Psi(\rho)]\big).
 \end{split}
\]
We claim
\[
                        V\ge B_+-B_T-B_i-M_0 .                      \tag{M9}
\]
Indeed \(\mathcal L B_+\ge0\), since above \(\rho=1\) the Bessel term solves the equation while subtracting the constant gives a positive right side. At \(\rho=1\) its derivative has a nonnegative jump. Both error terms satisfy \(\mathcal L B_T,\mathcal L B_i\le0\). For \(B_T\) the radial second derivative plus \(2/r\) times the first applies, and \(m^2/\rho^2\ge m^2/r^2\). After division by the term itself the upper bound is
\[
       -(1-0.90^2)K^2 p_*(r)^2+
                      0.90K\big(|p_*'(r)|+2p_*(r)/r\big).
\]
For \(B_i\) use the same expression with \(\rho\) and \(1/\rho\) in place of \(r\) and \(2/r\). On the whole lens, \(p_*^2\gtrsim h,\ |p_*'|=O(h^{-1/2})\), so the negative term dominates by \(Kh^{3/2}\to\infty\). The negative constant in (M9) also gives a nonnegative right side for \(\mathcal L\). On the outer sphere (M6)–(M7) give \(V\ge J_m(K\rho)-B_T\), with \(J_m(K\rho)\ge B_+\). On the inner cylinder use (M2) and \(B_+=0\), and on the artificial wall use (M8) and \(g_+\le1\). This proves (M9) by comparison, equivalently by testing the positive part of the difference in the weighted divergence form with weight \(\rho\).

Let \(d_*=c_0 h\) for a sufficiently small fixed \(c_0>0\). This scale will be decreased once below. In the disk of meridian radius \(2d_*\) about \((0,1)\), both \(r,\rho\) differ from one by at most \(2d_*\). Choose \(c_0\) so that throughout this disk \(\Psi(r)/E,\Psi(\rho)/E\in[0.98,1.02]\) for large \(K\). From (M4) and (M9), writing \(P=\sqrt{\rho}\,V\), we have in the part above the artificial graph
\[
        P\ge-e^{-1.65S}-2M_0 .                                       \tag{M10}
\]
The exponent for \(B_T\) before absorbing polynomial factors is at least \(0.90+0.90(0.98-0.002)>1.77\), and \(B_i\) has still stronger decay. On the small disk about \((0,1+d_*)\) of radius \(d_*/8\) we instead have
\[
                            P\ge e^{-1.10 S} .                        \tag{M11}
\]
To see this, here \(\rho\ge1+7d_*/8\), so \(K(\Psi(1)-\Psi(\rho))\ge c(c_0)S\) and \(J_m(K\rho)\) is exponentially larger than \(J_m(K)\) by (M6). For every fixed \(c_0>0\) this domination holds eventually. In (M11) and below take for now \(M_0\le e^{-3S}\). The choice of \(n\) paying this and the final condition is made in §6.

The comparison uses the genuine evanescence twice. First, an uncontrolled outgoing coefficient of the entire nonsymmetric core loses a factor from radius one to \(T\). Its possible adverse sign on the sphere loses another factor under comparison back to radius one. An estimate with only one of these factors would not dominate the true incident coefficient at the circle.

## 5. A complete positive arc, including the ends

The negative allowance \(e^{-1.65S}\) in (M10) is too large to carry unchanged to arbitrarily small distances from the seam. We eliminate it on a whole meridian arc meeting both sides. Define
\[
          W=P+2M_0,\qquad \mathcal V=(m^2-1/4)/\rho^2-K^2 .
\]
Then \((\Delta_2-\mathcal V)P=0\), with \(\Delta_2=\partial_x^2+\partial_\rho^2\), by the conjugation in (M5). In the disk of (M10),
\[
       0<\mathcal V\le C K^2 h,\quad
       (\Delta_2-\mathcal V)W\le0,\quad
       W\ge0\ \text{on the artificial sides}.
\]
Use scaled meridian coordinates \((X,Y)=(x,\rho-1)/d_*\), write \(l=(X^2+Y^2)^{1/2}\), and let \(\mathcal A\) be the part of \(1/2<l<2\) above the artificial graph. Its unit circular arc \(\Lambda\) means the portion of \(l=1\) from one side to the other in the region. In these coordinates the potential is \(0\le V_*\le C_2 c_0^2 S^2\). The constants in the next comparison depend on \(b,B_0\) but can be taken independent of small \(c_0\), \(K\), and \(n\) once \(K\) is sufficiently large.

Let \(W_-\) solve \((\Delta_2-V_*)W_-=0\) on \(\mathcal A\) in the scaled coordinates with boundary trace \(\max(0,-W)\). This is the usual coercive Dirichlet problem by subtracting the \(H^1\) negative part as a lift. Then \(0\le W_-\le e^{-1.65 S}\) by (M10). It vanishes on the artificial sides. The function \(W_+=W+W_-\) is a nonnegative supersolution by comparison. On the disk in (M11) it is at least \(e^{-1.10S}\).

Here are explicit uniform estimates for this fixed-width annulus. Its sides converge in \(C^2\) away from the vertex to the two rays of \(Y=g'(0)|X|\), in the sense that their \(C^2\) differences from these rays tend to zero uniformly on the annulus. The slopes lie in the compact interval \([-B_0,-b]\). The limiting rays meet all the circles in the annulus orthogonally. Consequently there is a common small radius \(r_b>0\) of interior and exterior tangent disks on both sides near the endpoints of \(\Lambda\), with the disks of twice that radius staying away from \(l=1/2,2\) and the opposite side. A tubular coordinate by nearest side holds there with the same uniform size after decreasing \(r_b\). The portion of \(\Lambda\) at distance at least \(r_b/4\) from the sides, and the half-radius inner disks of all the interior tangent disks just used, are accessible from the central disk in (M11) by uniformly finitely many overlapping interior disks of a fixed smaller radius, with their triples in \(\mathcal A\). For instance follow the unit circle from \((0,1)\) while staying at fixed distance from the sides, and join the tangent disk centres through the collar at that distance. In the limiting sectors these paths can be chosen in \(3/4<l<5/4\), of uniformly bounded length and positive clearance by the compact slope interval. The same paths with a short terminal correction work for the small \(C^2\) perturbations. A finite grid of disks of radius smaller than a tenth of that clearance covers the required compact sets.

For completeness the following comparison transports a positive lower bound through any such chain without using a Harnack estimate with an unspecified spectral cost. If a nonnegative supersolution is at least \(a_1\) on a disk of radius \(r_b'\) in a triple of interior disks, use on \(r_b'\le r'\le3r_b'\), with \(r'\) distance to the disk centre,
\[
        a_1\big(e^{-\sigma(r'-r_b')}-e^{-2\sigma r_b'}\big),
            \qquad \sigma=C_3(1+c_0 S).
\]
Choose \(C_3\) large depending on the fixed disk radii and \(C_2\) so that \(\sigma^2-\sigma/r'-V_*\ge0\) and \(\sigma r_b'\ge1\). The expression is a subsolution, nonpositive at the outer boundary and at most \(a_1\) at the inner. It gives a lower bound \(a_1 e^{-C_4(1+c_0 S)}\) on the doubled disk. Using only uniformly many steps gives
\[
           W_+\ge a_*=\exp\big(-1.10S-C_5(1+c_0 S)\big)
\]
on the compact sets just specified. Applying the same annular barrier on each interior tangent disk from radius \(r_b/2\) to \(r_b\) gives
\[
             W_+\ge \exp\big(-1.10S-C_6(1+c_0 S)\big)\,d_{\rm side}
\]
at points of the arc within \(r_b/4\) of a side, where \(d_{\rm side}\) is scaled distance to it. Indeed the exponential difference vanishes at the tangent radius with derivative of magnitude at least a constant times \(\exp(-C_6(1+c_0 S))\) times the transported lower bound, after adjusting \(C_6\).

On the other hand the **exterior** tangent disk gives
\[
                   W_-\le C_7 e^{-1.65 S}\,d_{\rm side}
\]
there. On the annulus from radius \(r_b\) to \(2r_b\) about that exterior centre use \(e^{-1.65 S}\log(r'/r_b)/\log 2\). It is a nonnegative supersolution since the potential is nonnegative, dominates at the outer circle, and the true \(W_-\) trace is zero on the intervening artificial side. Evaluate along the nearest normal at distance \(d_{\rm side}\).

Now fix \(c_0>0\) sufficiently small in terms of these uniform constants that the \(W_+\) exponent is less than \(1.35 S\) for large \(K\). This is consistent with the earlier bounds and does not change the limiting sector geometry. Subtracting \(W_-\) yields \(W\ge0\) on the whole arc \(\Lambda\). On any fixed angular subarc staying uniformly away from the two ends it gives \(W\ge e^{-1.45 S}\), decreasing \(c_0\) first if the chosen subarc requires more disks. By comparison \(W\ge0\) throughout the bounded region between the vertex and \(\Lambda\), since the intervening sides have nonnegative trace. The domain is Lipschitz at the reentrant corner and \(W\) is continuous there.

## 6. The corner and the true smooth-wall contradiction

The limiting opening of the fluid at the artificial vertex is \(\pi+2\arctan(-g'(0))\ge\pi+2\arctan b>\pi\). Hence the Euclidean sector of radius \(d_*\), symmetric about increasing \(\rho\), of fixed opening \(\omega=\pi+\arctan b\), lies inside this fluid except at its vertex when \(K\) is large. Its outer circular arc stays uniformly away from the ends of \(\Lambda\) in the scaled coordinates. Use ordinary unscaled meridian distance \(r'\) to \((0,1)\) and angle \(\vartheta\) from the first side of this sector. Choose
\[
          \ell_*=\pi/\omega,\qquad \delta=(1+\ell_*)/2<1,
          \qquad \sigma_*=C_8 K\sqrt h
\]
where \(C_8\) is large enough that \(\sigma_*^2\ge\mathcal V\). Compare \(W\) with
\[
         Y=e^{-1.45 S}\left(\frac{r'}{d_*}\right)^\delta
                 e^{\sigma_*(r'-d_*)}\sin(\ell_*\vartheta).
\]
The function \(Y\) is zero on the sides of this smaller sector and meets the lower bound on its circle. Its equation divided by \(Y\) in the interior is
\[
       \frac{(\Delta_2-\mathcal V)Y}{Y}
          =\frac{\delta^2-\ell_*^2}{r'^2}
               +\frac{(2\delta+1)\sigma_*}{r'}+\sigma_*^2-\mathcal V>0.
\]
It belongs to \(H^1\) up to the vertex. Thus \(W\ge Y\) by comparison. In particular on the middle ray \(x=0,\ \rho=1+r'\), there is a fixed \(B_1>0\) independent of \(n\) such that
\[
                      W\ge K^{-B_1} r'^\delta
                                          \quad(0<r'\le d_*).       \tag{M12}
\]
Here \(\sigma_*d_*=C_8c_0 K h^{3/2}\), and \(S=O(L\log K)\). For instance any \(B_1>(3+C_8c_0)L\) suffices eventually. By (M3) on the same ray we also have
\[
                       W\le C K^3 r'+2M_0 .                           \tag{M13}
\]
This uses the whole circle of actual smooth wall contacts at \(x=0,\rho=1\).

Fix any \(D_1>(B_1+4)/(1-\delta)\) and use \(r'=K^{-D_1}\). For large \(K\) this is smaller than \(d_*\), and the first term of (M13) is \(o(K^{-B_1}r'^\delta)\). Choose \(n_0\ge3\) so that
\[
                \frac{2 n_0}3-3>\max\{4L,\ B_1+D_1\delta+1\}.
\]
For \(n\ge n_0\), the error \(C_n K^3 h^n\) is eventually bounded by \(e^{-3S}\) and is also \(o(K^{-B_1}r'^\delta)\). This contradicts (M12). The choices depend only on the specified fixed bounds and are made before letting \(K\) grow. In particular the order of agreement and the number of controlled jets do not increase with \(K\).

## 7. Uniform errors, scope and countertests

One may instead assume \(|f(x,\phi)-g(x)|\le K^{-A_0}\) only on \(0\le x\le 10 h/b\), with the uniform \(C^2\) bounds and \(f(0,\phi)=g(0)=1\) as before. Use the inflated graph \(g(|x|)+K^{-A_0}\). Outside that strip any actual point of the lens is in the fluid by \(f(|x|,\phi)\le1-b|x|/2\), after taking \(K\) large. Inside, use just this upper graph and (M3). The artificial vertex now lies at \(x=0,\rho=1+K^{-A_0}\). In (M9) replace the constant \(J_m(K)\) in \(B_+\) by \(J_m(K(1+K^{-A_0}))\), so that \(B_+=0\) on the inflated graph. With \(A_0>2\) the change in \(K\Psi\) there is \(o(1)\), and the estimates in the local disk moved to the new vertex are unchanged. The bound \(M_0\le C K^{3-A_0}\) now suffices. In (M13) use \(C K^3(r'+K^{-A_0})\). Any \(A_0\) with \(A_0-3>\max\{4L,B_1+D_1\delta+1\}\) closes the same estimates. This is a small geometric error with exact physical matching, not a stability assertion about an approximate far field.

The proof tests the reentrant edge of the inner envelope. For the outer envelope alone the exterior opening can be smaller than \(\pi\), where a positive power profile with order greater than one is then consistent with a bounded gradient. Also the nonrotational perturbation tolerance used above is small. A general smooth transverse seam gives no such arbitrarily high order of angular agreement just from constant angle. The first obstacle to replacing (M1) by the angle condition alone occurs at (M8), where an \(O(x^2)\) variation of the graph, estimated against the full pressure bound by this method, gives \(O(K^3 h^2)\). This cannot be compared favorably to the small normalized incident coefficient. Nothing here asserts that every tangent-plane mirror geometry has the required jets.

For comparison, the simple \(x\)-translation balance in the chamber \(Q\subset\{x>0\}\) is
\[
                     \int_{\partial Q} n_x|\partial_n w|^2=0 .
\]
It follows from the divergence identity for the real \(x\)-momentum of a Dirichlet eigenfield, whether or not it is a physically illuminated mode. The two wedge sides near the seam can both have negative \(n_x\), while the positive-\(x\) extreme has positive \(n_x\). In addition, evenness gives the Neumann condition on the exposed part of the mirror plane and \(\partial_x p=0\), but derivatives of the actual exterior scattered wave need not vanish away from that plane. The single genuine plane enters (M6) through its precise Bessel coefficient, with the sign and the scale needed at the same time as the outgoing estimate (M7). A finite superposition omitting this azimuthal order does not supply the positive lower barrier. The method uses neither independent auxiliary illuminations nor a truncation of the actual outgoing wave.
