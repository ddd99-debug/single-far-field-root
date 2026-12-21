# Whole angular discrepancy controls the Robin error on a circular seam

Author calculation for CR VI. This module uses (G1)–(G3) of the accompanying proof of two-sided physical trace control. It rederives the needed detector with the normalization of MT, frozen commit 27d5735e82224fea3a5ded11f7f2afac92c53b02, review-rooms-04, manuscript (CM1)–(CM8), (ME1). The additional estimate is for the actual room Robin error, in an entire spectral band. It uses neither a far-field continuation estimate nor a separate reflector reading.

## A1. Statement

Assume the one-room geometry, notation, data and conclusions of (G1)–(G3). In the model coordinates of CR let \(z+iy=\rho e^{i\theta}\), \(\Gamma=\{x=0,\rho=b\}\), \(b>0\), \(a=(\rho-b-x)/\sqrt2,\ u=(\rho-b+x)/\sqrt2\). The room near this circle is
\[
 a>H_A(u,\theta),\qquad u<H_A(a,\theta),\qquad
 H_A(0,\theta)=\partial_u H_A(0,\theta)=0 .
\]
Use the whole angular variable with measure \(d\theta\). Assume one real phase \(f=\Re(\eta U_A)\), \(|\eta|=1\), has zero value, zero gradient and transverse Taylor term \(p(\theta)(-au)\) of degree two at the seam. This assumption concerns the actual exterior of \(A\), with its one-sided derivatives. In this module \(p\) denotes that coefficient, not the incident field.

For each \(0<\delta\le1\), let \(\mathcal E_\delta\) be the entire real Dirichlet spectral subspace of the room \(Q\) in \([1-\delta,1+\delta]\). For \(e\in\mathcal E_\delta\) there is a linear detector \(\mathcal C(e)\in L^2(S^1)\) characterized by A3 below. Its pairing with smooth \(h\) is the weak leading coefficient \(C_h\) of MT (CM7), and the smooth term \(p(\theta)(-au)\) has detector \(p\). Set
\[
 D_\delta=\min(1,\operatorname{dist}_{L^2(S^1)}
                         (p,\mathcal C(\mathcal E_\delta))).
\]
For each integer \(m>3\), with \(\alpha=(m-3)/(m+1)\),
\[
 D_\delta\le K_m\big(\delta^{-1}\sqrt{\Phi}+\Phi^{\alpha/2}\big),
 \qquad
 \Phi\ge c_m\min(\delta^2 D_\delta^2,D_\delta^{2/\alpha}).              \tag{A1}
\]
Constants are uniform under the compact smooth geometry and impedance assumptions of G7, with the stated circular coordinates, positive lower bound on \(b\) and a common tube. Only finite derivatives are needed for each fixed \(m\), including \(C^m\) bounds on the true phase trace near the seam and the smooth coordinates used below. No uniformity is claimed under degenerating attachments or increasing MT target orders.

In particular, given a uniform gap from 1 to the other Dirichlet levels take any fixed \(\delta\) strictly inside that gap. Then for every \(\varepsilon>0\)
\[
                   \Phi\ge c_\varepsilon\,\Delta_*^{\,2+\varepsilon},   \tag{A2}
\]
where \(\Delta_*\) is (ME1) with any fixed finite list of smooth real weights. Indeed restriction to these bounded linear readings gives \(\Delta_*\le K D_\delta\), and \(2/\alpha\downarrow2\). An analogous conclusion holds if the whole angular discrepancy is used. The bounds have content across a controlled family. They do not imply a positive lower bound when the discrepancy itself tends to zero.

## A2. Energy with a volume source

Flatten the room by
\[
 A=a-H_A(u,\theta),\qquad V=H_A(a,\theta)-u,\qquad
 (A,V)=d(\cos\phi,\sin\phi),\quad 0<\phi<\pi/2 .
\]
Here \(A,V\) are coordinate names only. The side \(A=0\) is the buried wall and \(V=0\) is the open interface. Multiplying a field by \(\sqrt\rho\) conjugates the cylindrical Laplacian to the transverse Laplacian plus \(\rho^{-2}\partial_\theta^2+1/(4\rho^2)\). The transverse linear change to \((a,u)\) is orthogonal. The inverse chart satisfies \(a=A+O(d^2),u=-V+O(d^2)\) with first derivative errors \(O(d)\). In the volume measure \(dA\,dV\,d\theta\), the transformed equation for \((-\Delta-\lambda)e=0\) becomes
\[
 -\operatorname{div}(B\nabla Y)=C_\lambda Y,\qquad Y=\sqrt\rho\,e,
 \quad B=B_0+E,\quad B_0=\operatorname{diag}(1,1,b^{-2}),\quad
 |E|\le Kd,\quad C_\lambda=J(\lambda+1/(4\rho^2)).
\]
Here \(J>0\) is the absolute Jacobian of the inverse chart. This follows by the divergence-form change of variables, including \(J\) in \(B\). The coefficients and their first derivatives are bounded in the fixed chart for \(0\le\lambda\le2\).

Write \(Q_r=\{0<d<r,\ 0<\phi<\pi/2,\ \theta\in S^1\}\) in these coordinates. Let \(Y\in H^1\) have zero trace on both sides and solve
\[
 -\operatorname{div}(B\nabla Y)=C_\lambda Y+F,\qquad
             \|F\|_{L^2(Q_r)}\le M r^2\quad(0<r<R).
\]
For fixed small \(R\) and \(r<R/2\) we claim
\[
 \|\nabla Y\|_{L^2(Q_r)}\le K_R r^2(\|Y\|_{L^2(Q_R)}+M),\qquad
 \|Y\|_{L^2(Q_r)}\le K_R r^3(\|Y\|_{L^2(Q_R)}+M).                       \tag{A3}
\]
Set \(I(r)=\int_{Q_r}\nabla Y\cdot B_0\nabla Y\). The interval \(0<\phi<\pi/2\) has Dirichlet Poincaré constant \(1/2\) in norm, so \(\|Y\|_{L^2(Q_r)}\le(r/2)\sqrt{I(r)}\), and on \(d=r\) the norm is bounded by \(r/2\) times the norm of \(r^{-1}\partial_\phi Y\). Test the equation with radial cutoffs times \(Y\), taking the limit to the indicator of \(Q_r\). For almost every \(r\), the flux term from \(B_0\) is \(\int_{d=r}Y\partial_dY\), bounded by \(r I'(r)/4\) by the distinct angular and radial energy terms. The error from \(E\) on \(d=r\) is bounded by \(Kr^2 I'(r)\), and that in the volume by \(Kr I(r)\). The potential costs \(Kr^2 I(r)\). The source costs \(K M r^3\sqrt{I(r)}\). Hence
\[
 (1-Kr-Kr^2)I(r)\le (r/4+Kr^2)I'(r)+K M r^3\sqrt{I(r)}.
\]
Where \(I(r)>0\) this implies
\[
 (\sqrt{I})'\ge(2/r-K)\sqrt{I}-K M r^2 .
\]
Multiply by \(e^{Kr}r^{-2}\) and integrate from \(r\) to \(R/2\). The resulting upper bound on \(\sqrt{I(r)}\) also holds where \(I(r)=0\), since \(I\) is nondecreasing. To bound \(I(R/2)\) use a smooth radial cutoff equal to one on \(Q_{R/2}\) and supported in \(Q_R\). Testing with its square times \(Y\) and absorbing the gradient cross term gives \(I(R/2)\le K_R(\|Y\|_{L^2(Q_R)}^2+M^2)\) by ellipticity and the bound on \(F\). This proves (A3).

## A3. Detector in the whole angular space

We give the limiting calculation to avoid assuming any strong Taylor expansion of an eigenfunction. For a single eigenfunction take \(Y=\sqrt\rho\,e,\ F=0\). For a smooth real \(h(\theta)\) and radial cutoff \(\chi\) supported in \(d<R/2\) and equal to one near zero put
\[
 D=\chi(d)d^{-2}\sin(2\phi)h(\theta),\qquad
 \Delta_0=\partial_A^2+\partial_V^2+b^{-2}\partial_\theta^2,
\quad
 L_h=\int_{Q_R}\big(Y\Delta_0D+D C_\lambda Y-E\nabla Y\cdot\nabla D\big).
\]
Classical derivatives of \(D\) are taken at \(d>0\). On the small annulus \(s<d<2s\), \(\|D\|_2+\|\Delta_0 D\|_2\le K_h s^{-1}\) by transverse harmonicity, and \(\|\nabla D\|_2\le K_h s^{-2}\). By (A3) the first two integrals there cost at most \(K_h s^2\|e\|_2\) in absolute integral, the third \(K_hs\|e\|_2\). Thus removing \(d<r\) changes \(L_h\) by \(O_h(r)\|e\|_2\).
Write
\[
 M_h(r)=\int Y(r,\phi,\theta)\sin(2\phi)h(\theta)\,d\phi\,d\theta .
\]
Integrating the equation against \(D\) over \(d>r\) and moving the constant principal part onto \(D\) gives for almost every small \(r\)
\[
 L_h+O_h(r)\|e\|_2=r^{-1}M_h'(r)+2r^{-2}M_h(r)+B_h(r),\qquad
 B_h(r)=\int_{d=r} D(E\nabla Y)\cdot e_d .
\]
Indeed the inner outward normal is \(-e_d\), both side traces vanish and the identity follows by radial cutoff approximation. The coarea formula and (A3) give
\(\int_s^{2s}|B_h(r)|\,dr\le K_h s^2\|e\|_2\).
Multiply the preceding identity by \(r^3\), so the two terms in \(M_h\) give \((r^2 M_h)'\). Integrating from zero, the integration constant must vanish by square integrability. Summing the error on dyadic annuli gives
\[
               r^{-2}M_h(r)=L_h/4+O_h(r)\|e\|_2.                       \tag{A4}
\]

Use the annular averaging operator
\[
 \mathcal A_s Y(\theta)=
 \frac{8}{\pi\sqrt b}\,\frac1s\int_s^{2s} r^{-2}
         \int_0^{\pi/2}Y(r,\phi,\theta)\sin(2\phi)\,d\phi\,dr .
\]
Cauchy–Schwarz with volume \(r\,dr\,d\phi\,d\theta\) gives
\[
            \|\mathcal A_s Y\|_{L^2(S^1)}
                 \le K s^{-3}\|Y\|_{L^2(Q_{2s})}.                       \tag{A5}
\]
Thus these averages are uniformly bounded by \(K\|e\|_2\) for the eigenfunction. By (A4) their pairings converge for every smooth \(h\) to \(2L_h/(\pi\sqrt b)\), which agrees with (CM7). Uniform boundedness and density give a weak \(L^2(S^1)\) limit \(\mathcal C(e)\). By finite linear combination the same holds for every element of the band, also with split eigenvalues. Its dimension is uniformly bounded by the count of Dirichlet eigenvalues at most 2 in a fixed containing ball, by zero extension and the min-max principle. In particular (A3) with bound \(K r^3\|e\|_2\) for the local \(L^2\) norm of \(\sqrt\rho\,e\) extends to all band elements by orthonormal expansion and Cauchy–Schwarz.

For the true phase the Taylor hypothesis gives
\(\sqrt\rho f=\sqrt b\,p(\theta)AV+O(d^3)\).
Since \(AV=d^2\sin(2\phi)/2\) and \(\int_0^{\pi/2}\sin^2(2\phi)\,d\phi=\pi/4\), its averages converge strongly to \(p\). In particular the sign convention agrees with the chamber side \(u<0\) to leading order.

## A4. Small physical trace and the inhomogeneous estimate

Write \(\tau=\sqrt\Phi\). From (G1) and (G3), taking the indicated real linear combination of both physical phases, there is an \(e\in\mathcal E_\delta\) with
\[
 \|\gamma f\|_{L^2(\Sigma)}\le K\tau,\qquad
 \|f-e\|_{L^2(Q)}\le K\delta^{-1}\tau,\qquad
 \|(-\Delta-1)e\|_{L^2(Q)}\le K\tau .                                 \tag{A6}
\]
The last field belongs to the same band, so A3 also gives
\[
 \|\sqrt\rho\,(-\Delta-1)e\|_{L^2(Q_r)}\le K r^3\tau .
\]
Here and below physical restrictions are expressed in the chart, whose densities are comparable to the physical volume near the seam.

Set \(t(A,\theta)=(\sqrt\rho f)(A,0,\theta)\). The zero value, zero gradient and quadratic term in A1 give
\[
 t(0,\theta)=\partial_A t(0,\theta)=\partial_A^2 t(0,\theta)=0 .
\]
Indeed the side \(V=0\) has \(u=O(A^2)\), \(a=A+O(A^2)\). Take \(R\) small enough that a \(2R\) trace chart is available. On \(0\le A\le R\) we have
\[
 \|t\|_{C^3}\le K_m\tau^\alpha,\qquad \alpha=(m-3)/(m+1),              \tag{A7}
\]
using \(m>3\) derivatives and a uniform \(C^m\) bound. To see this, at any point average forward in \(A\) and locally in \(\theta\) over a two-dimensional box of scale \(l<R/2\). For a derivative of order \(j\le3\), use a fixed smooth signed weight on \((0,1)\times(-1,1)\) reproducing that derivative at the origin on all polynomials of degree below \(m\). Such a weight exists by inversion of the polynomial Gram matrix with a nonnegative bump positive on an open subset. Scale the average by \(l^{-j}\). Taylor's formula gives error at most \(K_m l^{m-j}\), and the average itself is bounded by \(K_m l^{-1-j}\tau\) by (A6). Take \(l=\tau^{1/(m+1)}\) for small positive \(\tau\). At zero the trace vanishes and for larger \(\tau\) increase the constant.

On \(Q_R\) use the lift \(T(A,V,\theta)=t(A,\theta)\). Its value, first and second derivatives are bounded in modulus by \(K_m\tau^\alpha d^3,\ K_m\tau^\alpha d^2,\ K_m\tau^\alpha d\), respectively. For derivatives in \(\theta\), differentiate the zero Taylor data at \(A=0\) as far as required and use (A7) for the remaining Taylor bound. The function
\[
                         Y=\sqrt\rho(f-e)-T
\]
has zero Dirichlet traces on both sides. It solves the equation of A2 with \(\lambda=1\) and
\[
 F=-J\sqrt\rho\,(-\Delta-1)e+\operatorname{div}(B\nabla T)+C_1 T .
\]
The first term has the \(Kr^3\tau\) bound established above. The other terms have \(L^2(Q_r)\) norm at most \(K_m r^2\tau^\alpha\) by the derivative bounds and volume. Thus (A3), (A6) give
\[
 \|\sqrt\rho(f-e)\|_{L^2(Q_r)}
    \le K_m r^3(\delta^{-1}\tau+\tau^\alpha),\qquad 0<r<R/2 ,
\]
where the local \(L^2\) norm of \(T\) costs at most \(K_m r^4\tau^\alpha\). Applying (A5) and taking the weak limit proves
\(\|p-\mathcal C(e)\|_{L^2(S^1)}\le K_m(\delta^{-1}\tau+\tau^\alpha)\).
At least one of the two summands on the right must then be at least \(D_\delta/2\) including the constant. This proves (A1) and (A2).

For the strictly discarded chamber entry of MT, if the normalized full eigenspace has low-plus-discarded coefficient map \(v\mapsto(v_1,v_2,v_3,\xi v_1)\) and the measured phase has vector \((-1,0,0,0)\), its Euclidean distance to that image is \(|\xi|/\sqrt{1+\xi^2}\) by minimizing \((1+v_1)^2+v_2^2+v_3^2+\xi^2v_1^2\). For those data and the one-room hypotheses, (A2) gives a lower bound \(c_\varepsilon (|\xi|/\sqrt{1+\xi^2})^{2+\varepsilon}\). The independent geometric issue is whether a proposed material realizes this setup. The coefficient argument alone cannot replace that check.
