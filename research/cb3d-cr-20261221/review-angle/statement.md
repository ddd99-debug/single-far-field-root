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

