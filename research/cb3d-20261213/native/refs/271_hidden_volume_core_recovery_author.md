# A volume obstruction in the hidden common fluid of two freely changing obstacles

## Statement

Use distinct smooth three-dimensional original sound-soft CB obstacles contained in a fixed housing ball, with no nesting, common-fluid connectivity, smoothness bound, or topology restriction on the sequences. Let \(k_j\to k>0\), \(d_j\to d\), and use exactly the unit plane \(e^{ik_jd_j\cdot x}\) at each experiment. Suppose \(C_{1j},C_{2j}\) have equal full complex far fields for each \(j\). Write \(E_j\) for the unbounded component of their common fluid, \(G_{ij}\) for their own exteriors, and \(W_{ij}=G_{ij}\setminus\bar E_j\).

Fix two smooth CB core obstacles \(P_1,P_2\) in arbitrary relative positions, a compact \(K_0\) containing \(\bar P_1\cup\bar P_2\) in its interior, and an open neighborhood \(O\) of \(K_0\). Assume the following local Dirichlet convergence on \(O\) separately for each side.

* Any locally \(H^1\)-bounded sequence (including along subsequences) whose Sobolev representative is zero quasi-everywhere on \(\bar C_{ij}\) has every weak limit zero almost everywhere inside \(P_i\).
* For every smooth test compactly supported in \(O\setminus\bar P_i\), there are \(H^1\) tests, zero quasi-everywhere on \(\bar C_{ij}\), supported in a common compact subset of \(O\), converging strongly in \(H^1\) to that test.

These local conditions hold, for example, if every compact subset of \(P_i\) is eventually covered and on every compact subset of \(O\setminus\bar P_i\) the extra materials have capacity tending to zero. They allow arbitrary geometry beyond \(O\). Suppose
\[
            |(W_{1j}\cup W_{2j})\setminus K_0|\longrightarrow0 .        \tag{1}
\]
Then the two **true original core** far fields for the limiting single plane coincide. The zero-extended true fields on the changing obstacles converge strongly in \(H^1_{\rm loc}(\mathbb R^3)\) to the respective zero-extended true core fields. In addition, for each compact subset \(L\) of the fluid of \(P_i\) on which its true total field has no zero,
\[
                   \operatorname{cap}_N(L\cap\bar C_{ij})\to0.          \tag{2}
\]

In particular, if the original core columns differ, in any sequence satisfying the local convergence assumptions along which exact matches persist, the volume in (1) has strictly positive lower limit. If each material itself has volume tending to zero outside \(K_0\), a strictly positive lower limit for the volume **outside \(K_0\) of the bounded common-fluid components** is necessary. Their number, wall areas, capacities and topology are unrestricted. This applies even when the limiting cores have different shapes and are not nested. A coating or connected hard structure of positive limiting capacity is allowed. The core must satisfy the stated local convergence; no assertion solves the unrestricted conjecture.

## Proof

We use the previously independently reviewed physical visible-wall measure inequality, with its true domain and smooth-wall hypotheses unchanged. For clarity we detail how it yields the full-wall control needed here. On either real quadrature of the actual fields write \(V_j=\mathbf1_{E_j}u_{E_j}\) and \(w_{ij}=\mathbf1_{W_{ij}}u_{ij}\), with zero extensions. These agree with restrictions of the two true fields and \(\tilde u_{ij}=V_j+w_{ij}\) almost everywhere, where \(\tilde u\) is zero inside its own material. For \(L_j=\Delta+k_j^2\), the distributional bounds are
\[
      |L_j V_j|\le L_j|w_{1j}|+L_j|w_{2j}|,\qquad
      |L_j w_{ij}|\le L_j |w_{ij}|.                                    \tag{3}
\]
The first is the [visible conormal flux theorem and proof](visible-flux-capacitary-reconnection.md); it does not require the two fields to agree in a hidden joint-fluid chamber. The second follows by the same positive and negative part argument: \(L_j(w_{ij})_+\) and \(L_j(w_{ij})_-\) are positive distributions for the linear Helmholtz equation on each retained Dirichlet chamber, extended by zero. Testing inside by convex truncation away from zero, then taking the truncation level to zero, proves this on all of space. Equivalently use the positive distribution proof in the cited theorem. These supports lie in the bounded housing and the fields vanish continuously on their respective chamber boundaries. Thus for every compactly supported fixed smooth \(\phi\) and nonnegative smooth cutoff \(\chi\ge1\) near its support,
\[
 |\langle L_j\tilde u_{ij},\phi\rangle|
 \le \|\phi\|_\infty\sum_{l=1,2}(1+\mathbf1_{l=i})
             \int_{\operatorname{supp}\chi}|w_{lj}|\,|L_j\chi| .       \tag{4}
\]
Indeed test the positive measures on the right of (3) against \(\chi\) and integrate by parts in distributions. This controls the actual source on a complete individual wall, including nonvisible parts, through the physical fields on the two comparison regions. All statements apply to both real quadratures and after common positive rescaling.

Take a ball \(B_R\) containing the fixed housing with positive clearance. On its outer sphere denote by \(D_t\) the outgoing Dirichlet-to-Neumann operator and by \(\gamma\) the trace. Extend each true field \(U_{ij}\) by zero in its material. Testing its weak physical equation by itself gives
\[
 \|\nabla U_{ij}\|_{L^2(B_R)}^2-k_j^2\|U_{ij}\|_{L^2(B_R)}^2
 =\langle D_{k_j}\gamma U_{ij},\gamma U_{ij}\rangle+
     \langle \partial_\nu p_j-D_{k_j}\gamma p_j,\gamma U_{ij}\rangle .
\]
Here the real quadratic part of \(D_t\) is nonpositive on the sphere and its imaginary part strictly positive on nonzero traces, by the real and imaginary parts of \(t(h_l^{(1)})'(tR)/h_l^{(1)}(tR)\) in each spherical order. Local operator continuity at real \(k>0\) and the trace inequality imply
\[
             \|U_{ij}\|_{H^1(B_R)}
                     \le C(1+\|U_{ij}\|_{L^2(B_R)})
\]
uniformly for both sequences. Extension by zero across the sound-soft wall belongs to \(H^1\). These constants use no bound on wall charts.

Suppose the larger of the two \(L^2(B_R)\) norms tends to infinity along a subsequence. Divide **both** fields by it. Extract weak \(H^1(B_R)\), strong \(L^2(B_R)\) limits \(Z_i\), one with norm one. Incident forcing tends to zero for both. Their limits have zero values inside \(P_i\) by the first local condition. On \(O\setminus\bar P_i\) (within the ball) pass to the weak Helmholtz equation using the second condition. The tests can be localized to a slightly larger compact neighborhood of the given test support by a fixed cutoff, and are admissible in the energy space for the actual smooth Dirichlet wall. On \(\mathbb R^3\setminus K_0\) inside the ball, choose the \(\chi\) in (4) supported away from \(K_0\). The integrals on the right for these normalized fields tend to zero by Cauchy-Schwarz, (1) and the uniform \(L^2\) bounds. Hence \(Z_i\) solves the free homogeneous Helmholtz equation there too. Together these two open sets cover the whole original fluid of \(P_i\) in the ball. Since \(Z_i\in H^1\) and vanishes inside \(P_i\), its outside Dirichlet trace on \(\partial P_i\) is zero.

Both limits satisfy the homogeneous outgoing outer condition. Indeed in a fixed wall-free annulus at \(\partial B_R\) use smooth weak tests with arbitrary outer trace and pass to the weak identity, the traces converging weakly in \(H^{1/2}\) and \(D_{k_j}\to D_k\) in \(H^{1/2}\to H^{-1/2}\). The vanishing incident term gives precisely the outgoing condition, so the limits extend uniquely outside the sphere by outgoing solutions. Uniqueness on the connected own exterior of each fixed smooth \(P_i\) now gives \(Z_i=0\) outside \(\bar P_i\), hence everywhere. This contradicts the unit limit norm. Thus the actual complex fields on both sides are uniformly \(H^1\)-bounded on each enclosing ball.

Repeat the compactness and local testing without rescaling. In the exterior of \(P_i\) the resulting limit carries the limiting coefficient-one incident plane with outgoing correction, and has zero trace on its complete wall. It equals the unique physical core field \(U_{P_i}\), extended by zero. Uniqueness of the limit for each subsequence yields strong \(L^2_{\rm loc}\) convergence. The two fields for each \(j\) agree outside the fixed housing by Rellich, so the two core fields agree there and give identical complete far fields. We also have strong \(H^1_{\rm loc}\) convergence. In a fixed exterior annulus about any enclosing sphere, interior estimates for the free equations and strong \(L^2\) convergence on a slightly larger ball give smooth convergence after shrinking. The real part of the exact energy identity on that sphere, or direct integration of the physical flux there, therefore gives convergence of both Dirichlet integrals to those of their respective core fields. Weak gradient convergence and convergence of norms give the strong claim.

On the compact \(L\) of (2), let \(b>0\) be the minimum modulus of the analytic true core field. Multiply the discrepancy of the extended fields by a fixed smooth compact cutoff equal to one near \(L\), and take its modulus divided by \(b\). This \(H^1\) function is at least one quasi-everywhere on \(L\cap\bar C_{ij}\), since the changing field is zero there and the core value has modulus at least \(b\). Its energy tends to zero by strong local convergence. The variational characterization of Newtonian capacity gives (2).

For the last conditional claim, if the lower limit in (1) were zero, a vanishing subsequence would force equal core columns, contradicting the assumption. Off the two smooth walls (sets of zero volume), every point of \(W_{1j}\cup W_{2j}\) is either in one of the materials or in a bounded component of the common fluid. The last assertion follows by subtracting the vanishing material volumes. Finally the sample geometric conditions in the statement imply the local tests by multiplying each smooth test by one minus energy-small capacitary cutoffs supported near the material in a slightly larger compact subset of the open set; take a fixed outer cutoff and use the local Sobolev bound. Eventual coverage of interior compact sets gives vanishing of weak limits in \(P_i\) by exhaustion.
