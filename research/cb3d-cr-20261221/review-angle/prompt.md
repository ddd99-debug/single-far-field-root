Run_id: 20261221T140447Z_169565566704. Statement: Use the following three-dimensional scattering experiment. A legal material is a nonempty bounded path-connected open set with compact connected smooth one-sided embedded complete boundary and connected exterior. The physical sound-soft total solves the Helmholtz equation throughout its own exterior with zero wall trace. The sole incidence is the coefficient-one plane at the stipulated wave number and direction, and the scattered wave satisfies the outgoing Sommerfeld condition. Adopt the notation and single-chamber right-angle hypotheses given below.
Work at \(k=1,d=e_z\). Use the exact incident field \(p=e^{iz}\). Let \(A\) be legal, \(B=MA\), where \(M\) changes just the sign of \(x\). Assume the connected exterior \(G_A\) is partitioned into the connected open room \(Q=B\setminus\overline A\), the connected unbounded exterior \(E\) of the envelope \(O=\operatorname{int}\overline{A\cup B}\), and their open common face \(\Sigma\). The boundary of \(Q\) consists of \(\Sigma\), the buried face \(I\) and their common smooth closed edge \(\Gamma\). The boundary of \(E\) consists of \(\Sigma,M\Sigma,\Gamma\). The entire smooth wall of \(A\) consists of \(I,M\Sigma,\Gamma\). Both dihedra have interior angle \(\pi/2\) along \(\Gamma\). These subdomains are Lipschitz with smooth faces extending smoothly past the edge. In particular \(\overline\Sigma\cap\partial A=\Gamma\). The room is nonempty and lies in \(x<0\). The room volume alone gives \(|A\triangle B|>0\). All hypotheses on connectedness, smooth embedding and the partition are assumptions to check in any proposed construction.

Write \(L=-\Delta-1\), \(n\) for the normal on \(\Sigma\) pointing from \(Q\) to \(E\). Let \(U=U_A\) be the physical Dirichlet total, \(Z\) the outgoing Dirichlet total of \(O\) with the same incident field. Set
\[
 q=\partial_n Z,\qquad g_1=\Re q,\quad g_2=\Im q,\qquad
 f_A=U|_\Sigma,\qquad U_1=\Re U,\quad U_2=\Im U.
\]
The pressure is taken on the \(E\) side. The operator \(C=R+iH\) on \(L^2(\Sigma)\) is bounded, with \(R,H\) complexifications of real symmetric operators and \(H\ge c\,\mathrm{Id}\), \(c>0\).
Denote by \(v_j\) the solution of
\[
 Lv_j=0\ \text{in }Q,\quad v_j=0\ \text{on } I,\quad
 \partial_n v_j+C t_j=g_j,\quad t_j=v_j|_\Sigma.
\]
Let \(V_{ij}=\int_\Sigma g_i t_j\), \(\Phi=-\Im\operatorname{tr}V\),
\(w=v_1+i v_2,\ f=t_1+i t_2\).

For every fixed ball \(B_R\) containing \(\overline O\) in its interior there is a finite \(K\) such that
\[
 K^{-1}\sqrt{\Phi}\le \|f_A\|_{L^2(\Sigma)}
       \le K\|f\|_{L^2(\Sigma)}\le K^2\sqrt{\Phi},                      \tag{G1}
\]
\[
 \begin{split}
 &\|U-Z\|_{L^2(E\cap B_R)}+\|F_A-F_O\|_{L^\infty(S^2)}
       +\|F_A-F_B\|_{L^\infty(S^2)}+\|U-w\|_{L^2(Q)}
 \\
 &\hspace{12mm}+\sum_{j=1}^2\left(
       \|U_j-v_j\|_{L^2(Q)}+\|\Im v_j\|_{H^1(Q)}\right)
       \le K\sqrt\Phi .                                                \tag{G2}
 \end{split}
\]
Here \(R\) in \(B_R\) denotes a radius and \(F\) uses the coefficient of \(e^{ir}/(4\pi r)\). The quantitative control of both phases requires an estimate in addition to the bound for \(w\).

For the entire real Dirichlet spectral projection \(P_\delta\) of \(-\Delta_Q\) onto \([1-\delta,1+\delta]\), \(0<\delta\le1\), put \(e_j=P_\delta\Re v_j\). Then, with constants independent of \(\delta\),
\[
 \begin{split}
 \|L e_j\|_2&\le K\sqrt{\Phi},\\
 \|U_j-e_j\|_{L^2(Q)}+
 \sup_{\Psi\in H^2(Q),\,\Psi|_I=0,\,\|\Psi\|_{H^2}\le1}
 \left|\int_\Sigma (\gamma\Psi)(g_j-\partial_n e_j)\right|
     &\le K\delta^{-1}\sqrt{\Phi}.                                    \tag{G3}
 \end{split}
\]
Here \(\gamma\) means restriction to \(\Sigma\). Prove (G1)–(G3), with the exact interpretation of zero for equality of the entire complex far fields and the rescaling to any prescribed experiment. Derive the whole-band pressure-test lower bound (G8), the two-eigenvalue consequence and the physical logarithm obstruction (G10) under the stated expansion and uniform control assumptions. No conclusion for general CB is claimed. In (G3) the operator is extended by complex linearity if needed.
Prove also A1–4 and O1, O3 and O4 as appended, as general implications including the calculation for the given four-coordinate linear map. References to earlier examples, historical detector labels and prior audits are context only, not a request to prove the existence or identification of a specific historical example. Check the complete spectral subspace, interpolation, physical input and hidden fluid boundaries for the comparison of candidates. Historical chapter O2 is not used or asserted.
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

. Proof:
# theorem thm:rim_projection_and_order

## statement
Use the following three-dimensional scattering experiment. A legal material is a nonempty bounded path-connected open set with compact connected smooth one-sided embedded complete boundary and connected exterior. The physical sound-soft total solves the Helmholtz equation throughout its own exterior with zero wall trace. The sole incidence is the coefficient-one plane at the stipulated wave number and direction, and the scattered wave satisfies the outgoing Sommerfeld condition. Adopt the notation and single-chamber right-angle hypotheses given below.
Work at \(k=1,d=e_z\). Use the exact incident field \(p=e^{iz}\). Let \(A\) be legal, \(B=MA\), where \(M\) changes just the sign of \(x\). Assume the connected exterior \(G_A\) is partitioned into the connected open room \(Q=B\setminus\overline A\), the connected unbounded exterior \(E\) of the envelope \(O=\operatorname{int}\overline{A\cup B}\), and their open common face \(\Sigma\). The boundary of \(Q\) consists of \(\Sigma\), the buried face \(I\) and their common smooth closed edge \(\Gamma\). The boundary of \(E\) consists of \(\Sigma,M\Sigma,\Gamma\). The entire smooth wall of \(A\) consists of \(I,M\Sigma,\Gamma\). Both dihedra have interior angle \(\pi/2\) along \(\Gamma\). These subdomains are Lipschitz with smooth faces extending smoothly past the edge. In particular \(\overline\Sigma\cap\partial A=\Gamma\). The room is nonempty and lies in \(x<0\). The room volume alone gives \(|A\triangle B|>0\). All hypotheses on connectedness, smooth embedding and the partition are assumptions to check in any proposed construction.

Write \(L=-\Delta-1\), \(n\) for the normal on \(\Sigma\) pointing from \(Q\) to \(E\). Let \(U=U_A\) be the physical Dirichlet total, \(Z\) the outgoing Dirichlet total of \(O\) with the same incident field. Set
\[
 q=\partial_n Z,\qquad g_1=\Re q,\quad g_2=\Im q,\qquad
 f_A=U|_\Sigma,\qquad U_1=\Re U,\quad U_2=\Im U.
\]
The pressure is taken on the \(E\) side. The operator \(C=R+iH\) on \(L^2(\Sigma)\) is bounded, with \(R,H\) complexifications of real symmetric operators and \(H\ge c\,\mathrm{Id}\), \(c>0\).
Denote by \(v_j\) the solution of
\[
 Lv_j=0\ \text{in }Q,\quad v_j=0\ \text{on } I,\quad
 \partial_n v_j+C t_j=g_j,\quad t_j=v_j|_\Sigma.
\]
Let \(V_{ij}=\int_\Sigma g_i t_j\), \(\Phi=-\Im\operatorname{tr}V\),
\(w=v_1+i v_2,\ f=t_1+i t_2\).

For every fixed ball \(B_R\) containing \(\overline O\) in its interior there is a finite \(K\) such that
\[
 K^{-1}\sqrt{\Phi}\le \|f_A\|_{L^2(\Sigma)}
       \le K\|f\|_{L^2(\Sigma)}\le K^2\sqrt{\Phi},                      \tag{G1}
\]
\[
 \begin{split}
 &\|U-Z\|_{L^2(E\cap B_R)}+\|F_A-F_O\|_{L^\infty(S^2)}
       +\|F_A-F_B\|_{L^\infty(S^2)}+\|U-w\|_{L^2(Q)}
 \\
 &\hspace{12mm}+\sum_{j=1}^2\left(
       \|U_j-v_j\|_{L^2(Q)}+\|\Im v_j\|_{H^1(Q)}\right)
       \le K\sqrt\Phi .                                                \tag{G2}
 \end{split}
\]
Here \(R\) in \(B_R\) denotes a radius and \(F\) uses the coefficient of \(e^{ir}/(4\pi r)\). The quantitative control of both phases requires an estimate in addition to the bound for \(w\).

For the entire real Dirichlet spectral projection \(P_\delta\) of \(-\Delta_Q\) onto \([1-\delta,1+\delta]\), \(0<\delta\le1\), put \(e_j=P_\delta\Re v_j\). Then, with constants independent of \(\delta\),
\[
 \begin{split}
 \|L e_j\|_2&\le K\sqrt{\Phi},\\
 \|U_j-e_j\|_{L^2(Q)}+
 \sup_{\Psi\in H^2(Q),\,\Psi|_I=0,\,\|\Psi\|_{H^2}\le1}
 \left|\int_\Sigma (\gamma\Psi)(g_j-\partial_n e_j)\right|
     &\le K\delta^{-1}\sqrt{\Phi}.                                    \tag{G3}
 \end{split}
\]
Here \(\gamma\) means restriction to \(\Sigma\). Prove (G1)–(G3), with the exact interpretation of zero for equality of the entire complex far fields and the rescaling to any prescribed experiment. Derive the whole-band pressure-test lower bound (G8), the two-eigenvalue consequence and the physical logarithm obstruction (G10) under the stated expansion and uniform control assumptions. No conclusion for general CB is claimed. In (G3) the operator is extended by complex linearity if needed.
Prove also A1–4 and O1, O3 and O4 as appended, as general implications including the calculation for the given four-coordinate linear map. References to earlier examples, historical detector labels and prior audits are context only, not a request to prove the existence or identification of a specific historical example. Check the complete spectral subspace, interpolation, physical input and hidden fluid boundaries for the comparison of candidates. Historical chapter O2 is not used or asserted.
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

## proof
## G2. Boundary estimates used in the proof

Here are details of the analytic inputs, including the edge. All volume estimates in an unbounded domain are local up to its boundary on a prescribed large ball. One can use a larger concentric truncation enclosing all forcing and all cutoffs.

**Exterior solution operators.** The homogeneous Dirichlet outgoing problem on \(E\) or \(G_A\) has a bounded \(H^1\) solution operator for compactly supported \(L^2\) forcing and prescribed \(H^{1/2}\) boundary trace. To see this, truncate on a sphere of radius \(D\) strictly outside these sets of data. The outgoing Dirichlet to Neumann map on the sphere has multipliers \(h_\ell^{(1)\prime}(D)/h_\ell^{(1)}(D)\) in spherical harmonics. Their imaginary parts are strictly positive by the Bessel Wronskian, their real parts are nonpositive, and their moduli are bounded by \(1+(\ell+1)/D\). Indeed
\[
 |h_\ell^{(1)}(r)|^2=r^{-2}\sum_{j=0}^\ell
 \frac{(\ell+j)!(2j)!}{(\ell-j)!(j!)^2(2r)^{2j}} .
\]
For instance insert the finite radial polynomial expression for \(r h_\ell^{(1)}\) into \(u''+(1-\ell(\ell+1)/r^2)u=0\). Its squared modulus is a polynomial in \(1/r\) with constant term 1 and zero odd powers, since up to a constant phase and \(e^{ir}\) the polynomial is in \(i/r\) with real coefficients. It satisfies \(m'''+4(1-\ell(\ell+1)/r^2)m'+4\ell(\ell+1)m/r^3=0\), giving the displayed coefficients by recursion. Differentiate the log modulus and use the Wronskian to obtain the bounds.

Thus the truncated form with the sphere map subtracted is bounded on \(H^1\) and coercive after adding \(2\|u\|_2^2\). Lift boundary data, use compactness into \(L^2\), and use the imaginary part in the homogeneous problem to kill every sphere coefficient. The outgoing spherical continuation then vanishes and interior uniqueness gives zero. This proves invertibility and the stated estimate. The continuation used here is the standard outgoing expansion with radial factors \(h_\ell^{(1)}(r)/h_\ell^{(1)}(D)\). Convergence in \(H^1\) on bounded exterior annuli follows for \(H^{1/2}\) data by the integrated energy identity mode by mode, using the sign of the outer radial real part, the above derivative bound at \(D\) and the modulus bound \(D/r\). The outgoing condition and far field follow by Green representation on the sphere, first for finite sums and then by continuity of the layer integrals against the two sphere traces. In particular the kernel remains trivial when only the far field vanishes for an outgoing homogeneous solution outside a ball, by testing each outgoing mode at infinity. The incoming problem is obtained by conjugation. Total fields with the specified plane wave are obtained by solving for the scattered part. All uses of uniqueness from an open set below are for the constant coefficient Helmholtz equation on a connected open set, by analyticity in its interior.

**Right dihedron regularity.** On \(Q\) and \(E\), an \(H^1\) weak solution with \(L^2\) right side and zero Dirichlet trace is \(H^2\) locally up to the boundary, with norm bounded by a constant times the \(L^2\) right side plus the \(H^1\) norm on a larger neighborhood. Near the edge take normal distance coordinates to a smooth extension of the first face. The principal matrix in divergence form is block diagonal between normal and tangential variables, with a smooth positive density. The other face is a graph in one tangential variable over the normal distance and edge parameter. Its derivative in the normal distance vanishes at zero by orthogonality. Reflect evenly the two matrix blocks and density and oddly the solution and forcing through the Dirichlet face. The reflected graph is \(C^{1,1}\), and the coefficients become Lipschitz and uniformly elliptic. The equation holds weakly by testing the original equation against the reflected difference. A homogeneous Neumann condition on the second face would also reflect into a homogeneous Neumann condition by this same weak argument.

For clarity, the resulting local estimate on a flattened half patch follows by testing against \(-D_{-h}(\eta^2 D_h u)\) in either tangential direction, with \(D_h\) the difference quotient and \(\eta\) an interior patch cutoff allowed to reach the flat face. This test preserves zero Dirichlet trace and is admissible also for the homogeneous natural condition. The principal term bounds \(\|\eta\nabla D_h u\|_2^2\) from below up to an ellipticity factor. Terms from differentiating coefficients and the cutoff are bounded by \(K\|u\|_{H^1}(\|\eta\nabla D_hu\|_2+\|u\|_{H^1})\) by the Lipschitz bounds. The forcing term is bounded by the same expression with the first factor \(\|u\|_{H^1}\) replaced by its \(L^2\) forcing norm, since the difference quotient of the product is controlled by its first derivative. Absorb and pass to weak limits. Uniform ellipticity then recovers the second normal derivative in \(L^2\) from the equation. This works after \(C^{1,1}\) flattening, since that leaves coefficients Lipschitz. Smooth faces away from the edge require no reflection. In particular \(Z\) is \(H^2\) up to these faces on bounded sets, and \(q\in L^2(\Sigma)\).

**Robin inverse.** On \(X_Q=\{u\in H^1(Q):u|_I=0\}\) use the sesquilinear form
\[
 a(u,z)=\int_Q(\nabla u\cdot\nabla\bar z-u\bar z)
        +\int_\Sigma (C\gamma u)\overline{\gamma z}.
\]
The trace into \(L^2\) is compact on this bounded Lipschitz domain, so the form operator is an invertible positive shifted bulk operator plus a compact perturbation. In its kernel the imaginary part forces trace zero on \(\Sigma\). The normal derivative vanishes there too, in the weak sense. Extension by zero across an interior piece of \(\Sigma\) solves the homogeneous equation weakly and is zero on an open set. Thus the kernel is zero. This proves the bounded inverse on the full dual, including at any Dirichlet resonance. In particular \(L^2(\Sigma)\) Robin data give an \(H^1(Q)\) estimate.

**A trace estimate and its transpose.** If \(z\) solves the room Robin problem with datum \(h\in L^2(\Sigma)\), its trace on \(\Sigma\), extended by zero on \(M\Sigma\), belongs to \(H^1(\partial E)\) with norm at most \(K\|h\|_2\). The outgoing and incoming exterior Dirichlet to Neumann maps \(T_+,T_-\), using direction \(n\) into the exterior on \(\Sigma\) and the analogous direction on \(M\Sigma\), satisfy
\[
 \|T_\pm u\|_{L^2(\partial E)}\le K\|u\|_{H^1(\partial E)}.               \tag{G4}
\]
Each is symmetric for the bilinear pairing by the second Green identity and the vanishing of the sphere pairing between two outgoing solutions or two incoming solutions. The same estimate holds for the smooth exterior \(G_A\).

Here is a proof of the regularity needed for these statements. On a bounded patch of the room use a real smooth vector field \(X\) chosen globally so that \(X\cdot N\ge c_0>0\) on \(\Sigma\) and \(X\cdot N\le-c_0\) on \(I\), with \(N\) the outward normal of the room. At the edge take the difference of the two extended unit normals and combine the local choices by a partition of unity. Integrate the divergence of
\[
 X|\nabla z|^2-2\Re\big((X\cdot\nabla\bar z)\nabla z\big).
\]
The volume integral is bounded in absolute value by \(K(\|z\|_{H^1}^2+\|\Delta z\|_2^2)\) by cancellation of the mixed second derivatives. On \(I\) the boundary integrand for zero trace is \(-(X\cdot N)|\partial_N z|^2\). On \(\Sigma\) it is
\[
 (X\cdot N)(|\nabla_\tau z|^2-|\partial_N z|^2)
 -2\Re((X_\tau\cdot\nabla_\tau\bar z)\partial_N z).
\]
Absorbing the cross term bounds the tangential gradient on \(\Sigma\) and the normal derivative on \(I\) in \(L^2\) by \(K(\|z\|_{H^1}+\|\Delta z\|_2+\|\partial_N z\|_{L^2(\Sigma)})\).

For the initially weak solution use \((-\Delta+1)z=2z\) with fixed right side and approximate the Neumann data \(h-C\gamma z\) by smooth functions supported inside \(\Sigma\). The shifted mixed problem is coercive, hence these solutions converge in \(H^1\). Each belongs to \(H^2\) by the reflected homogeneous mixed estimate above near the edge and a smooth local Neumann lift away from it. The divergence identity for \(H^2\) functions is valid by the trace theorem and integration by parts. Each approximating trace on \(\Sigma\) vanishes along \(\Gamma\), since \(H^2\) embeds in continuous functions on this three-dimensional Lipschitz room by Sobolev extension. Thus it admits the asserted \(H^1\) zero extension on \(\partial E\) by the surface trace theorem. The uniform bounds and weak compactness give the claim for \(z\).

In the exterior choose a compactly supported \(X\) with positive dot product against both outward domain normals on the two faces. Use their sum near the edge. Apply the same identity with the opposite sign to bound the unknown normal derivative by the tangential gradient and local bulk norms. First take restrictions of smooth ambient functions for boundary data, subtracting their lifts to obtain \(H^2\) by the Dirichlet estimate. Such restrictions are dense in \(H^1\) on the Lipschitz boundary. Indeed one may localize by ambient smooth cutoffs to Lipschitz graph patches, approximate in the graph base by smooth functions, then extend in the vertical direction with a cutoff equal to one on the relevant graph. The exterior \(H^1\) estimate and weak definition of normal derivative pass the bound to the limit. This proves (G4).

## G3. Exact zero, including the physical normalization

Symmetry of the bilinear form \(a(u,\bar z)\) yields \(V=V^\top\). Its sesquilinear version gives
\[
 \Phi=\sum_{j=1}^2\int_\Sigma\bar t_j H t_j
 \quad\text{and}\quad
 c\sum\|t_j\|_2^2\le\Phi\le\|H\|\sum\|t_j\|_2^2.
\]
Neither real pressure can be omitted. If \(a_1g_1+a_2g_2\) vanished on any open face patch with real constants, \(a_1\Re Z+a_2\Im Z\) would have zero Cauchy data and hence vanish in \(E\). Its asymptotic on a ray with \(z\) increasing is \(a_1\cos z+a_2\sin z+O(|x|^{-1})\) where \(|x|\) here means Euclidean distance to the origin. This forces both constants to vanish.

Suppose \(\Phi=0\). Then both \(t_j=0\). Across \(\Sigma\), \(w\) and \(Z\) have zero value and the same derivative \(q\) in direction \(n\). Consequently their union gives an \(H^1_{\rm loc}\) function in \(G_A\) with finite \(H^1\) norm up to the physical wall on every bounded region. This follows from the weak first derivative formula on the Lipschitz pieces, whose interface terms cancel. The weak Helmholtz identity follows by the normal derivative cancellation for tests compactly supported in \(G_A\). The edge belongs to the boundary of \(G_A\) and the wall trace is zero on \(I\) and \(M\Sigma\), hence zero as a full Sobolev trace. Density of zero-trace tests also gives the weak equation up to the wall. There is no additional edge term. The field has the prescribed incident part and outgoing scattered part by its exterior restriction. It is \(U\) by uniqueness. Since \(M\) fixes the incident field and \(E\), uniqueness gives \(Z\circ M=Z\) and \(U_B=U\circ M\) in \(G_B\). Therefore \(F_A=F_B\) everywhere.

Conversely that far-field equality makes the two totals identical on \(E\) by outgoing uniqueness outside a ball and continuation. On \(\Sigma\) the trace vanishes by the \(B\)-wall and on \(M\Sigma\) by the \(A\)-wall, so this common field is \(Z\). The two real parts in the sense \(U_1,U_2\) above then solve the room problems with zero trace, by smoothness across the open interface and Green's identity on the room. Uniqueness proves \(\Phi=0\). In particular the impedance contributes nothing at an exact zero. No condition is imposed on any hidden component by this proof, which specifically assumes the one-room partition.

For \(P\) orthogonal with \(Pe_z=d\), \(D_{\rm phys}=k^{-1}P D\), the transformed total is \(U_D(kP^\top X)\). The incident coefficient is one, and the transformed far field is \(k^{-1}F_D(P^\top\omega)\) by the factor \(1/(4\pi k|X|)\). No half-turn is asserted.

## G4. Two jumps and the quantitative direction from Robin to physical traces

Define the piecewise field
\[
 W_Q=w-U,\qquad W_E=Z-U .
\]
It is zero on the corresponding physical faces \(I,M\Sigma\), and outgoing outside a ball. On \(\Sigma\) the jumps are exactly
\[
 W_Q-W_E=f,\qquad
 \partial_n W_Q-\partial_n W_E=-Cf.                                   \tag{G5}
\]
These formulas use \(C\) complex linear and the same direction of differentiation on both sides. We only use the piecewise field in this calculation. It need not belong to global \(H^1\).

Let \(Y\) solve \(LY=h\) with zero physical Dirichlet trace on \(\partial A\), outgoing in \(G_A\), for smooth volume forcing supported inside \(G_A\cap B_R\). Green's identity on the pieces gives
\[
 \int_{G_A}W h=-\int_\Sigma(YCf+f\partial_n Y).                         \tag{G6}
\]
Indeed the two Green integrands are \(Y\partial_N W-W\partial_N Y\) for the respective outward domain normals. The sphere term vanishes since both fields are outgoing. Local \(H^2\) up to \(\partial A\) bounds the trace and normal derivative of \(Y\) on \(\Sigma\) by \(K\|h\|_2\), using restriction of the \(H^2\) estimate to \(Q\). Density and duality bound \(\|W\|_{L^2(G_A\cap B_R)}\) by \(K\|f\|_2\).

For a pointwise far-field version use the adjoint test \(Y=U_A(\cdot;-\omega,1)\) with incident factor \(e^{-i\omega\cdot x}\). This is a mathematical test in a known domain, with no extra observation. The outgoing part has zero sphere pairing. For the incident factor the limit of
\(\int_{\partial B_D}(Y\partial_rW-W\partial_rY)\)
equals \(-F_W(\omega)=F_A(\omega)-F_O(\omega)\). Indeed exterior Green representation of an outgoing field gives the coefficient
\(\int_{\partial B_D}(W\partial_r e^{-i\omega\cdot x}-e^{-i\omega\cdot x}\partial_r W)\)
when the outgoing fundamental solution is \(e^{i|x-y|}/(4\pi|x-y|)\). Thus
\[
 F_A(\omega)-F_O(\omega)=\int_\Sigma (YCf+f\partial_nY).
\]
The local \(H^2\) bounds of these tests are uniform in \(\omega\) by the bounded smooth incident lifts. Reflection doubles the resulting upper bound at most when estimating \(F_A-F_B\).

To recover the two phases separately, note that \(\Im v_j\) solves the same room equation, has zero trace on \(I\), and has Robin datum
\[
 \partial_n\Im v_j+C\Im t_j=-H\overline{t_j}.
\]
This follows by taking the imaginary part of the equation with real \(g_j\). The room inverse bounds \(\|\Im v_j\|_{H^1}\le K\|t_j\|_2\). Combining this with the volume estimate for \(w-U\) proves (G2).

We next justify the interface \(L^2\) estimate all the way to the edge. For \(h\in C_c^\infty(\Sigma)\) use the outgoing \(Y\) in \(G_A\) solving \(LY=h\,\delta_\Sigma\) with zero Dirichlet trace. Its value is continuous across the open face and
\(\partial_nY_Q-\partial_nY_E=h\).
We claim
\[
 \|Y\|_{L^2(\Sigma)}+\|\partial_nY_Q\|_{L^2(\Sigma)}\le K\|h\|_2,        \tag{G7}
\]
with \(K\) independent of the distance of the support to \(\Gamma\).

To prove (G7), put \(G(x,y)=e^{i|x-y|}/(4\pi|x-y|)\), and first take the free layer \(S h=\int_\Sigma G(x,y)h(y)\,dS_y\). The density extends by zero smoothly on \(\partial B\). The potential has the stated jumps. In detail, its distributional equation follows from the fundamental solution. Locally subtract a continuous piecewise smooth function with the same derivative jump, such as \(-h(y)t_+\) times a cutoff in signed distance \(t\) into the plus side \(E\). The difference has \(L^2_{\rm loc}\) forcing and is locally \(H^2\) by interior elliptic regularity. This proves the jumps and piecewise \(H^2\) traces for the smooth densities used here. The trace on \(\Sigma\) is bounded on \(L^2\) by the weak singularity \(|x-y|^{-1}\). The one-sided derivative is bounded too. At a small normal offset \(\tau\) from a point \(x\in\partial B\) the derivative kernel is bounded in local charts by
\[
 K\left(1+|x-y|^{-1}+
          \frac{|\tau|}{(|x-y|^2+\tau^2)^{3/2}}\right),
\]
since \(|n(x)\cdot(x-y)|\le K|x-y|^2\). Both surface integrals of this majorant, in either variable, are uniformly bounded in \(\tau\). Schur's inequality and the one-sided trace limit give the bound.

The transverse layer \(S h|_{\partial A}\) has \(H^1(\partial A)\) norm at most \(K\|h\|_2\). To check this use edge coordinates \((s,\theta)\) on \(\Sigma\), \(s>0\), and \((y,\varphi)\) on \(\partial A\), with \(y\) signed. In nearby charts transversality makes the squared distance comparable to \(s^2+y^2+(\theta-\varphi)^2\), with bounded area densities. The kernel and its first derivatives are bounded by \(K\) times the reciprocal of that expression. Integrating in the edge variable gives a multiple of \(1/(s+|y|)\). The weights \(s^{-1/2}\) and \(|y|^{-1/2}\) satisfy the two Schur inequalities by scaling the integral of \(t^{-1/2}/(1+t)\) on \((0,\infty)\). This argument works in both directions, and the remaining separated pieces have bounded kernels. In particular it controls even derivatives transverse to the target face.

Correct \(S h\) by an outgoing homogeneous Dirichlet solution in \(G_A\) with boundary value \(-S h|_{\partial A}\). This correction has \(H^1\) trace and \(L^2\) normal derivative on \(\partial A\) with the same bound by (G4). Its exterior representation consists of single and double layers on the closed smooth surface \(\partial A\). The single layer, its first derivatives, and the undifferentiated double layer obey exactly the transverse bounds just proved. For a first derivative of the double layer, write \(N(y)\) for either choice of unit normal on \(\partial A\), and sum in \(k\):
\[
 \partial_{x_i}(N_k\partial_{y_k}G)
 =-(N_k\partial_{y_i}-N_i\partial_{y_k})\partial_{y_k}G
     -N_i\Delta_yG.
\]
The bracketed vector field is tangent to the closed source surface. Integrate it by parts there onto the \(H^1\) density and include its bounded surface divergence. The remaining term has \(\Delta_yG=-G\) since the open target face is disjoint from \(\partial A\). This reduces every kernel to the transverse estimates. The correction therefore proves (G7) for the sum \(Y\).

Use the two Green identities again, now with zero volume forcing on each open piece. The interface term gives
\[
 0=-\int_\Sigma\left(YCf+f\partial_nY_Q+W_E h\right),
 \qquad W_E|_\Sigma=-f_A.
\]
This identity is valid also at the level of weak normal traces by density of tests vanishing on the other physical face and the variational Robin equation. In particular the test \(Y_Q\) vanishes on \(I\). No trace of a derivative concentrated on an edge is added to the prescribed weak data. Hence \(\|f_A\|_2\le K\|f\|_2\) by (G7) and density. Finally \(\|f\|_2\le(2/c)^{1/2}\sqrt{\Phi}\).

## G5. Reverse estimate for the physical trace

Let \(\widetilde{f_A}\) be \(f_A\) extended by zero to \(M\Sigma\). This is the trace of \(U-Z\) on \(\partial E\), belongs to \(H^1(\partial E)\) by smoothness of \(U\) and zero physical wall trace at the edge, and
\[
 d=\partial_n(U-Z)|_\Sigma=(T_+\widetilde{f_A})|_\Sigma .
\]
Take \(d_1=\Re d,d_2=\Im d\), \(f_{A,1}=\Re f_A,f_{A,2}=\Im f_A\). The problem for \(U_j-v_j\) has zero data on \(I\) and Robin data \(d_j+C f_{A,j}\) on \(\Sigma\). For arbitrary \(h\in L^2(\Sigma)\), let \(z\) solve the same homogeneous room equation with Robin datum \(h\) and zero trace on \(I\). Then
\[
 \int_\Sigma h(f_{A,j}-t_j)=\int_\Sigma (\gamma z)(d_j+C f_{A,j}).
\]
To estimate the \(d_j\) term, use the two combinations of
\(T_+\widetilde{f_A}\) and \(T_-\overline{\widetilde{f_A}}\)
giving the real and imaginary parts. Move each operator by bilinear symmetry to the zero extension of \(\gamma z\). Its \(H^1(\partial E)\) norm is at most \(K\|h\|_2\) by G2. Thus (G4) bounds the right hand side by \(K\|h\|_2\|f_A\|_2\). This proves \(\sum_j\|t_j\|_2\le K\|f_A\|_2\), and finishes (G1).

Consequently fixed bounded coercive choices of the auxiliary impedance on the same geometry give comparable \(\sqrt\Phi\) by comparison through \(\|f_A\|_2\). This does not justify adding slopes across different objectives without the constants.

## G6. Full spectral band and pressure estimates

Use the Dirichlet Laplacian on the bounded room, with its real orthonormal eigenbasis by compactness and self-adjointness of the shifted form inverse. The domain is \(H^2(Q)\cap H^1_0(Q)\) by G2. For arbitrary \(h\in L^2(Q)\) let \(Y\) be the Dirichlet inverse of \(L\) on the complement of the band, with forcing \((1-P_\delta)h\). Then
\[
 \|Y\|_{H^2(Q)}\le K\delta^{-1}\|h\|_2 .
\]
Indeed its \(L^2\) norm is at most \(\delta^{-1}\|h\|_2\) by expansion, its gradient is bounded using the energy identity, and the Dirichlet estimate applies. Green's identity gives
\[
 \int_Q v_j(1-P_\delta)h=-\int_\Sigma t_j\,\partial_nY .
\]
The \(L^2\) trace bound for this derivative proves \(\|(1-P_\delta)v_j\|_2\le K\delta^{-1}\sqrt\Phi\). Taking \(Y=P_\delta h\) instead, the same Green identity with left side \(\int_Q v_j LP_\delta h\) and \(\|P_\delta h\|_{H^2}\le K\|h\|_2\) gives \(\|LP_\delta v_j\|_2\le K\sqrt\Phi\).

For a real \(\Psi\in H^2(Q)\) vanishing on \(I\), subtract the Green identities for \(\Re v_j\) and \(e_j\):
\[
 \int_\Sigma (\gamma\Psi)(g_j-\partial_n e_j)
   =\int_\Sigma(\gamma\Psi)\Re(Ct_j)+\int_\Sigma(\Re t_j)\partial_n\Psi
      +\int_Q(\Re v_j-e_j)L\Psi+\int_Q\Psi L e_j .
\]
This proves the pressure bound and its complexified version. Using (G2) for the real parts gives the other claims of (G3).

Here are two lower bounds. Take any finite collection of real tests \(\Psi_a\) as above. Define \(G_{aj}=\int_\Sigma(\gamma\Psi_a)g_j\) and \(D_\delta e=(\int_\Sigma(\gamma\Psi_a)\partial_n e)_a\) for real \(e\) in the band. Denote by \(P_D\) the orthogonal projection onto the range of \(D_\delta\) in the finite test space. If \(K\) is the bound in (G3), then
\[
 \sqrt\Phi\ \ge\
 \frac{\delta\|(\mathrm{Id}-P_D)G\|_{\rm F}}
      {\sqrt{2}K(\sum_a\|\Psi_a\|_{H^2}^2)^{1/2}} .                      \tag{G8}
\]
Here \(\|\cdot\|_{\rm F}\) is Frobenius norm and at least one test is nonzero. If the band rank is at most one, the numerator norm is at least the smaller singular value of a two-column \(G\) of full rank. Such tests always exist. The smooth real functions supported inside \(\Sigma\) separate \(g_1,g_2\) by G3, and lift by normal extension and cutoff to smooth tests avoiding \(I\). This yields a positive lower bound whenever the band rank is too small. For a fixed room the same method detects failure of exact conormal membership even at arbitrary multiplicity by taking a narrow band containing only the eigenvalue 1, or no eigenvalue. Indeed smooth tests can be chosen injective on the finite real span of \(g_1,g_2\) and all conormals in that band. The numerical value of (G8) requires actual estimates of its operator constants and spectral projections.

A different lower bound uses a fixed subregion \(D\Subset Q\). Define the smallest singular value
\[
 \mu=\min_{a_1^2+a_2^2=1}\|a_1U_1+a_2U_2\|_{L^2(D)}>0
\]
for nonempty open \(D\), by continuation to infinity. Subtracting \(e_j\) from \(U_j\) in (G3) shows that, if \(\sqrt\Phi<\delta\mu/(2\sqrt 2 K)\), the two \(e_j\) span a plane with smallest singular value at least \(\mu/2\) in the room norm. Every unit vector of this plane has \(L\)-image of norm at most \(2\sqrt2 K\sqrt\Phi/\mu\). Hence at least two Dirichlet eigenvalues, counted with multiplicity, lie within this distance of 1. Otherwise a vector of the plane orthogonal to that smaller spectral subspace contradicts its norm bound by eigenfunction expansion. This uses both real phases of the *same* incident wave.

## G7. Consequences for a controlled family

All estimates hold locally uniformly over compact smooth families of nondegenerate one-room configurations. Here this means compact in common smooth ambient coordinate charts carrying all faces and seams and preserving the stated hypotheses, with parameters \(C\) continuous in pulled-back \(L^2\) operator norm and \(c\) uniformly positive. Indeed local ellipticity, chart bounds, partitions, trace estimates, the crossing kernel comparisons and the normal sign bounds in G2 and G4 are uniform on sufficiently small chart neighborhoods. After pullback by smooth ambient changes fixed outside a ball, the volume and surface coefficients of the variational forms vary in operator norm. The bounded inverses at each configuration stay bounded nearby by the Neumann series. The same proof applies to \(U\) and its local derivatives via smooth Dirichlet regularity and the prescribed incident lifts. A finite cover suffices. Thus one can also choose a uniform positive lower bound for \(\mu\) by local interior balls and continuity. Bounds need not persist if charts collapse or invertibility constants diverge. In particular the estimates do not infer compact geometry from small error.

Here is a direct test of a physical exterior logarithm. Fix \(O\) and a smooth edge arc with smoothly varying transverse coordinates \((a,u)\) vanishing at the edge and a longitudinal parameter \(\theta\). Work in a closed angular interval strictly inside \(E\), writing \((a,u)=d(\cos\varphi,\sin\varphi)\). Set \(d=r s,\ 1<s<2\). On the arc and interval assume the following actual expansion in \(L^2(ds\,d\varphi\,d\theta)\) as \(r\downarrow0\):
\[
 Z=\sum_{j=0}^{l} (rs)^j B_j(\varphi,\theta)
      +(rs)^l A(\varphi,\theta)\log(rs)+o(r^l),
 \qquad \|A\|_2>0,                                                     \tag{G9}
\]
with integer \(l\ge0\). One can use both fields multiplied by the same smooth positive weight instead. Assume a common bound for the transverse derivatives of \(U\) up to order \(l+1\) on the radial segments to the edge. This holds on the compact families specified above. Let \(\Pi\) project in \(L^2(1,2;ds)\) off all powers \(1,s,\dots,s^l\). Then
\[
 \|\Pi Z\|=r^l\|\Pi(s^l\log s)\|_2\|A\|_2+o(r^l),\qquad
 \|\Pi U\|\le K_l r^{l+1}.
\]
The first coefficient is positive by independence from the polynomial span. The second bound follows by one-sided Taylor expansion along each ray, whose interior lies entirely in \(E\). Hence for all sufficiently small \(r>0\) the volume norm of \(Z-U\) on the patch is at least
\(\tfrac12 c_0 r^{l+1}\|\Pi(s^l\log s)\|_2\|A\|_2\),
where \(c_0^2r^2\) bounds its physical volume density below in these variables. Equation (G2) yields
\[
 \Phi\ \ge\ \frac{c_0^2}{4K^2}\,r^{2l+2}
              \|\Pi(s^l\log s)\|_2^2\,\|A\|_2^2 .                        \tag{G10}
\]
One fixed small radius works for the controlled family. For an individual wall the same argument gives exclusion with a radius allowed to depend on it. This distinguishes the obstruction to exact matching from a uniform positive infimum. The assertion is conditional on an actual expansion of the specified exterior solution. No nonzero coefficient for a particular envelope follows from formal incompatibility tests on arbitrary leading data alone.

Finally, (G1) detects a nonzero reflected-wall reading at an interior point of \(\Sigma\). If \(|f_A(P)|\ge a>0\) and its tangential derivative is bounded by \(J\) on a surface disk of intrinsic radius \(r_0>0\) about \(P\), then
\[
 \sqrt{\Phi}\ge \frac{a}{2K^2}
       |\operatorname{disk}_{\Sigma}(P,\min(r_0,a/(2J)))|^{1/2}
\]
with the evident interpretation at \(J=0\) and with \(K\ge1\) enlarged as in (G1). This test requires the stipulated interface. It does not transfer a reading from another room or another material.


# The two frozen MT tests, chamber ordering and comparison of exact candidates

This is an author calculation for CR Sections III and VI. The historical inputs are the two distinct constructions of MT at commit 27d5735e82224fea3a5ded11f7f2afac92c53b02. No new existence claim for the historical constructions, exact Robin zero or general CB conclusion is made. The geometric and ordering arguments below also apply independently of those constructions.

## O1. A geometric check that rules out missing interfaces

Assume \(A,B\) are legal materials whose smooth connected walls intersect transversely exactly in one connected smooth closed curve \(\Gamma\). Each wall cut along \(\Gamma\) has two connected open faces, one inside the opposite material and the other outside its closure. Indeed a defining function for the opposite wall restricts to a submersion along \(\Gamma\). Its two signs in a small collar each give a connected strip by compactness and connectedness of the curve. Every component off the curve meets a strip. Otherwise it would be both open and closed on the connected wall, since any relative frontier off the curve is impossible in a locally connected surface. The signs separate the strips globally, since to pass from the inside to the outside of the other solid one must meet its wall.

Consider any one of the four open regions specified by the two strict inside/outside signs in space. Its boundary consists of the appropriate face of each wall and the common curve. The smooth-face and transverse quadrant models give both inclusions in this assertion. This boundary is connected, and near each boundary point the region has a basis of connected one-sided patches by these same charts. Consequently the component incident to each boundary point is unique and locally constant there. Each component of the open region has nonempty boundary, entirely in the boundary of that region. It follows that the open region is connected. In particular there is no hidden common exterior component. These charts also show that the union of the two closed solids is the closure of the interior of their union, with exterior boundary made of exactly the two exposed faces and \(\Gamma\).

Now let \(B=MA\) and assume \(\Gamma\) is the circular seam of CR with the indicated local wall orientation \(G_A=\{a>H_A(u,\theta)\}\) and \(H_A(0,\theta)=\partial_u H_A(0,\theta)=0\). Orthogonality gives the two right-angle dihedra. The open room \(Q=B\setminus\overline A\) cannot meet \(x=0\), and near the seam it contains \(a>0,\ u<0\) in any smaller transverse sector and at sufficiently small radius. Hence connectedness puts all of \(Q\) in \(x<0\). The same boundary description gives its two open faces \(I=\partial A\cap B\) and \(\Sigma=\partial B\cap G_A\) and gives \(\partial E=\Sigma\cup M\Sigma\cup\Gamma\). The remaining points of \(G_A\) off \(Q\) and \(E\) lie precisely on \(\Sigma\). Smooth joining of \(I\) and \(M\Sigma\) in \(\partial A\) is the original wall condition. Thus the two-face formulation includes the entire exterior transmission problem. Neither an extra room nor interface data from behind a second seam enter this case.


In O3 define a triple reference $Q_0$ to be any room satisfying
$\lambda_1(Q_0)<1=\lambda_2(Q_0)=\lambda_3(Q_0)=\lambda_4(Q_0)<\lambda_5(Q_0)$ (O1). References to MT examples are labels of possible inputs only. In A1 the finite-list $\Delta_*$ denotes the Euclidean distance between the vector of readings of $p$ and the image of the full eigenspace at one under the same readings applied to $\mathcal C$. Use the signed detector convention of A3 here, not any comparison with an external source.
## O3. Which ordered modifications are ruled out

Throughout this section conduct the original fixed-plane experiment on each proposed legal mirror geometry. Chamber spectra are those of the entire transformed room, counted with real multiplicity. Equality of all far fields for one such pair implies that 1 is a Dirichlet eigenvalue of its room of multiplicity at least two by the exact zero argument in G3 and independence of the two physical phases. This also follows by continuation of a linear combination from the room to infinity.

Here is a quantitative strict domain comparison. Let bounded connected Lipschitz domains \(D_1\subsetneq D_2\) be given, with \(D_2\setminus\overline{D_1}\) containing a nonempty open set, as is automatic for such a proper inclusion. Write \(\lambda=\lambda_j(D_2)\), \(g>0\) for the gap to the next *strictly* larger level there, and
\[
 \sigma^2=\min_{\substack{-\Delta e=\lambda e,\ e\in H^1_0(D_2)\\
                              \|e\|_{L^2(D_2)}=1}}
                     \|e\|_{H^1(D_2\setminus\overline{D_1})}^2>0 .
\]
Positivity follows by compactness of the eigensphere and interior continuation in \(D_2\). Then
\[
           \lambda_j(D_1)-\lambda_j(D_2)
               \ge \frac{g\,\sigma^2}{2(1+\lambda+g)} .                  \tag{O2}
\]
Indeed choose a real \(L^2\)-unit vector in the span of the first \(j\) modes of \(D_1\), extended by zero, orthogonal to all strictly lower \(D_2\) modes. Write it as \(u=e+r\), the level component and the strictly higher component in \(D_2\). If \(\eta=\lambda_j(D_1)-\lambda\), the eigenbasis expansion gives
\[
 \|r\|_2^2\le\eta/g,\qquad
 \|r\|_{H^1}^2\le (1+\lambda+g)\eta/g .
\]
For \(\eta<g/2\), \(\|e\|_2^2>1/2\), and on the missing open set \(r=-e\). This proves (O2). For \(\eta\ge g/2\) it follows from \(\sigma^2\le1+\lambda\).

Take the triple room \(Q_0\) of (O1). Then all of the following statements hold.

* Every proper subroom \(Q\subsetneq Q_0\) satisfying the CR geometric hypotheses fails the match, since \(\lambda_2(Q)>1\). This permits arbitrary non-small changes on the ordered side.
* Every proper superroom \(Q\supsetneq Q_0\) with \(\lambda_6(Q)>1\) also fails, since \(\lambda_4(Q)<1\). The only possible index at one would be five. This includes all sufficiently small smooth strict enlargements, independently of their supports.
* With the envelope fixed and with \(C\) fixing the same objective, both nonmatching conclusions give lower bounds for \(\Phi(Q)\). For a subroom use \(\delta=\min(1,\tfrac12(\lambda_2(Q)-1))\). For a superroom satisfying the indicated sixth-level test use \(\delta=\min(1,\tfrac12(1-\lambda_4(Q)),\tfrac12(\lambda_6(Q)-1))\). In either case the full band has rank at most one, so (G8) with two independent pressure readings bounds \(\Phi(Q)\) below by a positive constant times \(\delta^2\). Signs and the positive spectral displacements can also be certified by (O2). Constants in the pressure estimate require actual bounds as in G7.

For any reference room with an isolated level 1 of multiplicity \(m\), \(p\) levels below one, (O2) similarly excludes every sufficiently small ordered strict change. For shrinkage the levels from \(p+1\) onward move above 1 and all lower levels stay below 1 for small changes. For enlargement the first \(p+m\) move or remain below 1, and the rest stay above 1. Continuity for small \(C^1\) ambient perturbations is immediate from the pulled-back Rayleigh quotients. This applies in particular to the MT doublet without guessing its lower count. 

These tests exclude endpoints. A path may leave resonance and may also cease to be ordered. They do not state a monotonicity law for the Robin objective.

## O4. Comparison if the envelope actually admits matching candidates

There is another ordering restriction that does not assume the buried walls to be comparable or in a common graph chart. Take two legal one-room configurations \((A_i,MA_i)\) for the same envelope, \(\Sigma\) and unit plane wave. Assume each is an exact matching candidate. Let \(Q_i\) denote their rooms and \(U_i=U_{A_i}\). Both \(U_i\) agree with \(Z\) in the envelope exterior \(E\), and thus agree on the connected component \(H\) of \(G_{A_1}\cap G_{A_2}\) containing \(E\). No agreement is assumed on other fluid components.

For each \(i\), consider the open components within the two sets
\[
                   Q_i\cap H,\qquad Q_i\setminus\overline H .
\]
The first set is nonempty because every interior point of \(\Sigma\) has a fluid neighborhood common to both configurations meeting \(E\). On each of the indicated components \(D\), \(U_i\) solves Helmholtz with zero Dirichlet trace, including at arbitrary contacts of the buried walls. To verify this, on \(\partial Q_i\) the field vanishes by the physical wall and exact interface constraints. Any other boundary point lies in \(Q_i\cap\partial H\). It belongs to \(\partial A_{3-i}\), since it is a limit of the common component, is interior to \(G_{A_i}\), and cannot be interior to both fluid domains. Equality inside \(H\) and continuity up to both true walls therefore give \(U_i=0\) there. The asserted boundary alternatives follow because components of open sets in space are open and relatively closed in those sets, and \(\partial\overline H\subset\partial H\). The restriction is \(H^1_0(D)\) even for a non-Lipschitz \(D\). For either real component \(z\) approximate by \(\operatorname{sgn}(z)(|z|-\epsilon)_+\), which has compact support in \(D\) by the continuous zero boundary values and converges in \(H^1(D)\). The latter follows by dominated convergence and the vanishing of the Sobolev gradient almost everywhere on the zero set. Interior mollification finishes the approximation.

On every such nonempty \(D\), \(\Re U_i,\Im U_i\) are linearly independent by continuation in the whole connected \(G_{A_i}\) and the prescribed unit incident wave at infinity. Their zero extensions from \(D\) to the room span a plane of Rayleigh quotient 1. Take any \(N\) distinct components from the two sets. These planes have disjoint open supports and give a \(2N\)-dimensional subspace of \(H^1_0(Q_i)\) on which every nonzero vector has quotient 1. In particular
\[
 \#\{\lambda_j(Q_i)\le1\}\ge2N,\qquad
 \#\{\lambda_j(Q_i)<1\}\ge2N-2 .                                      \tag{O3}
\]
For the second inequality project this subspace orthogonally off all strictly lower modes by taking its intersection with their orthogonal complement. Every member of that intersection is a global eigenfunction at one, by the Rayleigh quotient. Its restriction to the first chosen component belongs to the indicated two-dimensional plane. Restriction there is injective by interior continuation on \(Q_i\), so the intersection has dimension at most two. This proves (O3).

If \(\lambda_2(Q_i)=1\), or more generally \(\lambda_4(Q_i)>1\), there can be only one component. Thus \(Q_i\setminus\overline H\) is empty. Then \(Q_i\subset Q_{3-i}\). Indeed \(Q_i\subset\overline H\) cannot meet the open opposite solid, and cannot contain a point of its wall since a full neighborhood would meet that solid. Hence \(Q_i\subset G_{A_{3-i}}\), and the common exterior partition places it entirely in the other room. If this index condition holds for both candidates, their rooms and physical walls coincide. This statement compares hypothetical **successful** candidates. 

The unsigned volume or presence of additional buried contacts alone is insufficient to turn these restrictions into a universal lower bound. A crossing, nonordered change of a failed room is not excluded by the index comparison.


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


Use AGENTS.md to verify the above proof for the statement.