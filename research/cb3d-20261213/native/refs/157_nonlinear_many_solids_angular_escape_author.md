# Uniform quadratic small-capacity expansion about a true obstacle and nonlinear angular escape for thin connected enlargements

## Statement

Fix any original smooth CB material \(A\), prescribed \(k>0,d\in S^2\), a clearance \(h>0\), and FF4 normalization. Let \(U(y;\omega)\) be the true field of \(A\) for direction \(\omega\), \(u=U(\cdot;d)\). Let \(E\) be the closure of a bounded smooth solid, permitting any finite number of smooth components, \(\operatorname{dist}(E,\overline A)\ge h\); assume the fluid outside \(\overline A\cup E\) is connected. Write \(\lambda_E\) for its positive Newtonian equilibrium measure, normalized by the kernel \(G=1/(4\pi |x|)\), and \(\eta=\lambda_E(\mathbb R^3)=\operatorname{cap}_N(E)\). There are constants \(C,\eta_0>0\) depending just on \(A,k,h\) such that, for \(0<\eta\le\eta_0\),
\[
 \sup_{\theta\in S^2}\left|F_{A\cup E}(\theta;d)-F_A(\theta;d)
       +\int u(y) U(y;-\theta)\,d\lambda_E(y)\right|\le C\eta^2.   \tag{1}
\]
Here \(A\cup E\) denotes the corresponding closed-solid Dirichlet problem. The estimate is uniform in diameter, component count, gaps between components and their boundary charts. It concerns actual positive-sized solids. If each component is attached by a smooth thin tube along a disjoint arc in a tree connecting to \(A\), with the smooth joins contained in shrinking neighborhoods, then (1) with \(C+1\) holds for all sufficiently thin **positive** tubes for that design. For ball components the true enlarged CB wall has the genus of \(A\). The permissible tube width can depend on the entire design.

Fix \(a\in(0,1)\). If the exact true difference in (1), or its thin-tube connected version just described, has zero spherical harmonics in all degrees through \(n\), there are constants \(C_a,c_a>0\) such that
\[
 \int |u|^2\,d\lambda_E\le
 C_a\left(e^{-c_a n}\int_{k|y|\le an}|u|\,d\lambda_E+
               \int_{k|y|>an}|u|\,d\lambda_E+\eta^2\right).         \tag{2}
\]
In particular, if \(|u|\ge\gamma>0\) on the auxiliary solids, there are \(\eta_\gamma>0,n_\gamma,\delta_\gamma>0\) uniform in all those designs such that \(\eta\le\eta_\gamma,n\ge n_\gamma\) and exact finite-harmonic equality force at least \(\delta_\gamma\eta\) of the equilibrium mass to be at \(k|y|>an\). If \(E\subset\{k|y|\le an\}\), one instead has the normalized concentration bound
\[
 \eta^{-1}\lambda_E\{|u|\ge t\}
       \le C_a t^{-2}\big(e^{-2c_a n}+\eta\big),\qquad t>0.         \tag{3}
\]
These statements address a bounded-housing limit of positive additions. An arbitrary full-data comparison need not have this form.

## Proof

Use the homogeneous \(\dot H^{-1}(\mathbb R^3)\) norm with Newton energy, so
\(\langle \bar\rho,G*\rho\rangle=\|\rho\|_{-1}^2\) for compact finite-energy charges. Choose a real smooth compactly supported cutoff \(0\le\chi\le1\) equal to one near \(E\) with
\[
 \|\nabla\chi\|_2\le C\sqrt\eta,\qquad
 |\operatorname{supp}\chi|\le C\eta^3,\qquad
 \|\chi\|_2\le C\eta^{3/2}.                                        \tag{4}
\]
Indeed take a smooth admissible capacitary test \(b\ge1\) near \(E\) with squared energy at most \(2\eta\). The homogeneous Sobolev inequality bounds \(\|b\|_6\) by \(C\sqrt\eta\); smoothly clip it between levels \(1/2\) and \(3/4\). This uses total capacity, independently of diameter. For any bounded \(C^1\) function \(f\) with bounded derivative and a charge supported on \(E\),
\[
 |\langle \rho,f\rangle|\le C\|\rho\|_{-1}
      (\sqrt\eta\|f\|_\infty+\eta^{3/2}\|\nabla f\|_\infty).        \tag{5}
\]

Let \(G_A^+(x,y)=\Phi^+(x-y)+H_A(x,y)\) be the true outgoing Dirichlet Green kernel of \(A\); \(\Phi^+(x)=e^{ik|x|}/(4\pi|x|)\). Away from \(\overline A\) by \(h/2\), the correction \(H_A\), its first derivatives in either variable and its mixed first derivatives are uniformly bounded, also for unbounded \(x,y\). To see this, the free kernel as load on the fixed wall and its \(y\) derivatives have uniformly bounded fixed-order boundary norms when \(y\) has this clearance. Fixed-obstacle exterior estimates bound the scattered response and its first \(x\) derivatives on compact collars; outside an enclosing sphere the outgoing representation from an intermediate sphere gives uniform bounds. Increase the fixed boundary norm order as needed. Cut off each spatial variable smoothly near \(\overline A\), leaving clearance \(h\) unmodified, to obtain a global smooth extension of this correction with the same bounds. Extend each \(U(y;\omega)\) in the same manner with uniformly bounded first derivatives for real directions, using the plane trace and same fixed-wall estimates. Below, the corrections and tests are extended only to estimate norms; the exact layers use physical values on \(E\).

Put \(K(x,y)=(\Phi^+-G)(x-y)+H_A(x,y)\) with the just-extended correction. It and its first-derivative bounds are uniform, in the weak sense at \(x=y\), while its mixed derivative is bounded by \(C(1+|x-y|^{-1})\). This follows directly from the radial expansion of \((e^{ikr}-1)/(4\pi r)\); its linear-in-\(r\) term has a locally integrable Hessian and no atomic second derivative in dimension three. For charges \(\rho,\tau\) supported on \(E\),
\[
 |\langle\bar\tau,K\rho\rangle|\le C\eta\|\tau\|_{-1}\|\rho\|_{-1}
                         \quad(0<\eta\le1).                         \tag{6}
\]
For details write an arbitrary homogeneous negative-norm charge as the divergence of an \(L^2\) vector field of norm \(\|\rho\|_{-1}\), by Fourier inversion or the Newtonian gradient. Insert \(\chi(x)\chi(y)\) into the kernel and integrate by parts in both variables. Cauchy–Schwarz uses the \(L^2(dx\,dy)\) norm of its mixed gradient as a Hilbert–Schmidt bound. The term with both cutoffs differentiated is \(O(\eta)\) by (4); the two single-cutoff derivative terms are \(O(\eta^2)\). For the remaining term put \(S=\operatorname{supp}\chi\). Rearrangement or a radial split gives \(\sup_y\int_S|x-y|^{-2}dx\le C |S|^{1/3}\). Its double-integral square root therefore costs \(O(|S|^{2/3}+|S|)=O(\eta^2+\eta^3)\). These estimates also justify the integrations by parts by smoothing the radial kernel and then passing to the mixed Sobolev limit. Equivalently the continuous kernel on the smooth charge surfaces is obtained from that approximation; the smooth physical and equilibrium densities below are finite measures. Consequently the real part of the form of \(G_A^+\) bounds \((1-C\eta)\|\rho\|_{-1}^2\) from below. Choose \(\eta_0\) so this factor is at least \(1/2\).

Let \(\sigma\) be minus the true material-outward conormal density on \(\partial E\) of the full \(A\cup E\) total field, times surface measure. By Green representation in the background exterior (or zero extension into the extra solids) its outgoing correction to \(u\) is \(G_A^+\sigma\), and on \(\partial E\) this layer has trace \(-u\). The sign uses \((-\Delta-k^2)\Phi^+=\delta_0\). The FF4 kernel of this Green layer is \(U(y;-\theta)\) by mixed reciprocity, also obtained by symmetry of \(G_A^+\) and sending one argument to infinity. Define \(\sigma_0=-u\lambda_E\). The Newton potential of the equilibrium measure equals one on every smooth conducting wall. Both charges have finite energy; equilibrium density for each fixed smooth exterior boundary is smooth, and bounded multiplication preserves its finite energy. Constants for density smoothness are not used. The surplus on testing the trace equation with \(\sigma_0\) has sign irrelevant to the estimate and is represented by
\[
 r(x)=\int\big[(u(x)-u(y))G(x-y)-K(x,y)u(y)\big]\,d\lambda_E(y).
\]
For fixed \(y\in E\) the bracket has size \(O(1)\) using the globally Lipschitz extended \(u\), and its \(x\) gradient is \(O(1+|x-y|^{-1})\). The directional discontinuity at \(x=y\) of the first term is harmless in \(H^1_{\rm loc}\). From (4) and \(\int_S|x-y|^{-2}\le C|S|^{1/3}\), its product with \(\chi\) has homogeneous \(H^1\) norm \(O(\sqrt\eta)\), uniformly in \(y\). Integrate against the positive measure of mass \(\eta\), obtaining
\[
          |\langle\bar\tau,r\rangle|
                      \le C\eta^{3/2}\|\tau\|_{-1}.
\]
For finite-energy surface densities the trace calculation may equivalently be made with diagonal cutoffs and smoothing; for each fixed \(y\) the singular point has zero Newtonian capacity, and the uniform \(H^1\) bound and integration against \(\lambda_E\) justify the pairing. Coercivity (6) at \(\tau=\sigma-\sigma_0\) gives \(\|\sigma-\sigma_0\|_{-1}\le C\eta^{3/2}\). Apply (5) to \(U(y;-\theta)\) to obtain the uniform far error \(O(\eta^2)\) in (1).

For each fixed positive design, shrinking the connecting arcs' tube neighborhoods recovers its disconnected far field uniformly on \(S^2\). Enclose the geometry in one fixed ball and use the exact outgoing DtN on its boundary. The zero-extended Dirichlet \(H^1\) spaces converge in the sense of Mosco: weak limits are zero on the old solids, and smooth tests supported away from those solids (allowing outer traces) can also be cut off near each arc for \(o(1)\) energy by a logarithmic transverse cutoff between radii \(\epsilon^2,\epsilon\). Endpoint balls have vanishing cost. These tests are dense for the smooth limit solids. A fixed Gårding estimate on the ball, weak compactness, compact volume and trace \(L^2\) convergence and limiting radiation uniqueness give bounded physical \(H^1\) norms by normalized contradiction. The signs follow from the negative real elliptic principal part of the outgoing spherical DtN. Passing to the limit with recovery tests identifies all weak limits as the unjoined solution. The map from outer Dirichlet trace to angular far field is compact into \(C(S^2)\), by the smooth outgoing spherical kernel. This proves uniform convergence in observation angle. Choose widths to cost at most \(\eta^2\); for a tree of disjoint arcs to ball components the surface operation is connected sum with spheres, retaining original genus, one smooth connected wall and connected own exterior.

For completeness, the angular input for (2) is the proven filtered time-reversal estimate angular-bandwidth-passive-housing.md, proof SHA256 3e1f816b4f9aa6101b747408be38ab7dcd098b99102ee92d533ec68e22a67292, independent run 20261129T045656Z_f9177c6c98a0. Specifically, for \(J_\mu(\theta)=-\int u U(y;-\theta)d\mu\) it gives a real degree-\(n\) functional with uniformly bounded angular sup norm and
\[
 \big|\Lambda_n(J_\mu)+\int |u|^2 d\mu\big|
 \le C_a e^{-c_a n}\int_{k|y|\le an}|u|d\mu+
                C_a\int_{k|y|>an}|u|d\mu .
\]
It uses \(\overline u=U(y;-d)-ik/(8\pi^2)\int\bar F_A U(y;-\theta)\,d\sigma(\theta)\) and a bounded angular cutoff reproducing degrees through \(bn\) with \(a<b<1\). The plane approximation on \(k|y|\le an\) follows from the Chebyshev ellipse estimate \(e^{an\sinh t-bnt}\), also for the fixed scatterer's smooth boundary responses. Here we use the actual equilibrium measure and (1), and pay the uniform scalar error \(C_a\eta^2\). If the measured harmonics vanish, the scalar of the actual difference is zero, proving (2). With \(|u|\ge\gamma\), its left side is at least \(\gamma^2\eta\), and \(\sup|u|\) is finite. Pick \(n_\gamma\) large and \(\eta_\gamma\) small so the exponential and quadratic terms together absorb at most half this quantity, giving the stated positive fraction outside. When \(E\) is entirely inside, Cauchy–Schwarz and elementary absorption give \(\int |u|^2d\lambda_E/\eta\le C_a(e^{-2c_an}+\eta)\), proving (3).
