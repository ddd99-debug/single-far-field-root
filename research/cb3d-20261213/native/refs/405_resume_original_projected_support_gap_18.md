# Quantitative transverse support from one high-frequency sound-soft column

Consider original smooth bounded three-dimensional CB materials \(A,B\) with equal complete far field for the same coefficient-one plane \(e^{ikd\cdot x}\), \(k\ge1\), \(|d|=1\). Let \(h_A(n)=\max_{\bar A}x\cdot n\). Suppose both bodies lie in a fixed ball, \(A\) ranges in a compact smooth family of embedded complete walls, and the actual physical conormal of \(B\) satisfies
\[
            \|\partial_{\nu_B}U_B\|_{L^1(\partial B)}\le C(1+k)^p .       \tag{1}
\]
For every \(0<\beta<1/3\) there is a uniform \(C_\beta\) such that every such exact match satisfies
\[
       \sup_{\substack{n\cdot d=0\\|n|=1}}
                        \big(h_A(n)-h_B(n)\big)_+
                                      \le C_\beta k^{-\beta}.             \tag{2}
\]
The compact smooth family condition can be restricted to the needed supporting charts, including a uniform graph cylinder free of other wall pieces. The constants depend on the housing, these charts, \(\beta\), and (1). No nesting, convexity, common-fluid connectivity or curvature lower bound is assumed. In particular, if both sides satisfy the same chart and conormal assumptions then the convex hulls of their orthogonal projections onto \(d^\perp\) are within \(C_\beta k^{-\beta}\) in Hausdorff distance. This is a consequence of a single original physical equality at the displayed frequency, not an assumption of any nearby frequency equality.

For a fixed smooth nontrapping \(B\), (1) holds with \(p=1\) uniformly in \(d\). The outgoing scattered wave has Dirichlet value \(-e^{ikd\cdot x}\) with \(k\)-weighted \(H^1\) norm \(O_B(1+k)\) on its fixed wall. The sharp exterior Dirichlet-to-Neumann estimate gives this bound for the \(L^2\) norm of its normal derivative. The incident derivative satisfies it as well, and the surface area is fixed. The conormal is uniformly bounded also for \(0\le k\le1\), by the fixed forward inverse through the decaying Laplace limit. The same use is available for a star-shaped smooth body from the star-shaped DtN estimate. [Baskin, Spence and Wunsch, Theorem 1.4](https://arxiv.org/abs/1504.01037), [Spence, *Wavenumber-explicit bounds in time-harmonic acoustic scattering*](https://doi.org/10.1137/130932855)

## A support patch accessible to the common exterior

Fix \(n\perp d\) with \(\delta=h_A(n)-h_B(n)>0\), and choose \(x_0\in\partial A\) with \(n\cdot x_0=h_A(n)\). Let \(t\) be a unit tangent vector perpendicular to \(d\). In a fixed graph cylinder at \(x_0\),
\[
 X(s,u)=x_0+s d+u t+h(s,u)n,\qquad h(0,0)=0,\quad Dh(0,0)=0,\quad h\le0.
\]
The exterior is the side above the graph, since every point strictly above the support plane of \(A\) is exterior. The chart radii, the ambient cylinder heights and all fixed derivatives of \(h\) can be bounded uniformly in orthonormal tangent coordinates by the smooth compactness hypothesis. Set \(\delta_0=\min(\delta,1,\delta_{\rm chart})\), with \(\delta_{\rm chart}>0\) a fixed suitably small constant. On \(|s|,|u|\le c\delta_0\) the graph has height at least \(-C c^2\delta_0^2>-\delta/2\), for sufficiently small fixed \(c>0\). The short vertical segment above each graph point up to the support plane and slightly beyond it is in the exterior of \(A\), and stays above all of \(B\). Its upward continuation to infinity from above the supporting plane remains outside both. Thus the upper local wall is exposed to the unbounded *common* fluid irrespective of hidden chambers or global intersection of the two shapes.

By Rellich, uniqueness along this common fluid and boundary continuity, the actual total of \(B\) vanishes on that patch. With \(\sigma_B=-\partial_{\nu_B}U_B\,dS\), the genuine outgoing representation is \(U_B=p+\Phi_k*\sigma_B\) in its own exterior, \(\Phi_k(z)=e^{ik|z|}/(4\pi|z|)\). Choose a real \(\alpha\in C_c^\infty((-1,1)^2)\) with \(\int\alpha=1\), and \(\rho=c\delta_0\). Integrating the wall identity at \(X(\rho v_1,\rho v_2)\) after multiplying by \(\alpha(v)e^{-ik d\cdot X(\rho v_1,\rho v_2)}\) gives
\[
   1=\left|\int_{\partial B} H(y)\,d\sigma_B(y)\right|,\qquad
   H(y)=\int\alpha(v)
             \frac{e^{ik\phi(\rho v_1,\rho v_2;y)}}{4\pi|X(\rho v_1,\rho v_2)-y|}
                     \,dv,\quad
   \phi=|X-y|-d\cdot X .                                               \tag{3}
\]
This identity uses the true field on both complete original walls.

## Uniform oscillation on a shrinking surface patch

Fix \(y\in\bar B\), write \(r=|x_0-y|\), \(\ell_0=(x_0-y)/r\), and \(a_y=|\ell_0-d|\). The housing gives \(r\le R\) for a fixed \(R\), and the support gap gives
\[
                r\ge\delta,\qquad a_y\ge|\ell_0\cdot n|\ge\delta/r .
\]
On the patch, \(|X-y|\) is comparable to \(r\), and the unit vector \(\ell=(X-y)/|X-y|\) differs from \(\ell_0\) by at most \(C\rho/r\). Hence \(|\ell-d|\) is comparable to \(a_y\) if \(c\) is chosen sufficiently small. Likewise \(|h_s|\le Cc\delta_0\le CcR a_y\). Since \(|\ell\cdot n|\le|\ell-d|\),
\[
           \partial_s\phi=-\tfrac12|\ell-d|^2+h_s\ell\cdot n
                                 \le -c_1 a_y^2 .                       \tag{4}
\]
All constants can be chosen before \(y\) is selected.

For integration by parts normalize the phase to
\[
             \psi(v;y)=\frac{\phi(\rho v_1,\rho v_2;y)-\phi(0,0;y)}
                                    {\rho a_y^2}.
\]
Its \(v_1\) derivative is bounded away from zero by (4). Its higher \(v_1\) derivatives are bounded uniformly, including when \(y\) is simultaneously close to the wall and almost in the incident direction. For the second derivative before rescaling use
\[
 \partial_s^2\phi=
       \frac{|(I-\ell\otimes\ell)X_s|^2}{|X-y|}+h_{ss}\ell\cdot n .
\]
Here \(|(I-\ell\otimes\ell)X_s|\le C a_y\) and \(|\ell\cdot n|\le C a_y\). Consequently \(\rho|\partial_s^2\phi|/a_y^2\le C(\rho/r+\rho/a_y)\le C'\). For \(m\ge3\), differentiating the distance and the smooth charts gives \(|\partial_s^m\phi|\le C_{m,R}r^{1-m}\); the upper bound \(r\le R\) absorbs the lower derivative terms. Hence
\[
 \frac{\rho^{m-1}|\partial_s^m\phi|}{a_y^2}
      \le C_m\frac{\delta_0^{m-1} r^{1-m}r^2}{\delta^2}
      \le C_m(\delta_0/r)^{m-3}\le C_m .
\]
The fixed derivatives in \(v_1\) of \(|X(\rho v)-y|^{-1}\) are \(O_{m,R}(r^{-1})\) because \(\rho/r\le c\). Integrating repeatedly in \(v_1\) with \((ik\rho a_y^2\,\partial_{v_1}\psi)^{-1}\partial_{v_1}\), and using the undifferentiated bound for small \(k\rho a_y^2\), now gives
\[
 |H(y)|\le C_N r^{-1}(1+k\rho a_y^2)^{-N}
            \le C_N\delta_0^{-1}(1+c_2 k\delta_0^3)^{-N}.             \tag{5}
\]
This holds for every integer \(N\ge1\).

From (1), (3), and (5) it follows that \(\delta_0^{3N+1}\le C_N k^{p-N}\) for \(k\ge1\). Thus for large \(k\) the gap is below both constants used in \(\delta_0\), and \(\delta=\delta_0\). Taking \(N\) such that \((N-p)/(3N+1)\ge\beta\) proves (2); the bounded initial frequency interval is absorbed by the housing. For the two-sided conclusion, the support function of the projected convex hull is \(h_A(n)\) for \(n\perp d\), and likewise for \(B\). The supremum of the absolute support-function difference equals the Hausdorff distance for compact convex sets.

## All-frequency scale ratios for nonconvex templates

Fix any connected smooth original template \(A_0\), and any connected smooth original template \(B_0\) whose true conormal has uniformly polynomial \(L^1\) growth for every incidence and is bounded down to zero frequency. There is a finite \(C(A_0,B_0)\) such that an exact matching pair of independently translated, rotated and dilated copies satisfies
\[
                           \frac{\operatorname{scale}(A_0)}
                                {\operatorname{scale}(B_0)}
                                  \le C(A_0,B_0)                         \tag{6}
\]
at every positive original frequency and unit direction. If both templates have the conormal bound, both ratios are bounded. This applies in particular to smooth nontrapping templates and to the star-shaped class above, and the larger template in (6) may have arbitrary geometry or genus.

Normalize a putative violating sequence by the scale and rigid motion of \(B_0\). The physical comparison is then between a fixed \(B_0\) at some \(k_j>0,d_j\) and \(x_j+L_j R_j A_0\) with \(L_j\to\infty\). The unit phase from common translation does not affect equality. The original exposed-contact theorem gives nonempty material intersection for any distinct equal pair, so in the coordinates of \(A_0\) the normalized images \(L_j^{-1}R_j^T(B_0-x_j)\) converge after extraction to a point \(y_*\in\bar A_0\). The normalized incidences converge to \(d_*\). Choose \(n\perp d_*\) with \(h_{A_0}(n)>n\cdot y_*\). Such a direction exists because the orthogonal projection of the open material contains an open planar disk. Take \(n_j\perp R_j^Td_j\) converging to \(n\), and maximizing support points on \(A_0\). Their normalized gaps to the whole shrunken \(B_0\) stay bounded below. The exposed patch proof applies uniformly in these unit-template coordinates. Its phase parameter is \(k_jL_j\), and its physical Green denominator has the additional factor \(L_j^{-1}\). The normalized patch integral of the original incident term has modulus one, regardless of the center phase. Therefore
\[
              1\le C_N L_j^{-1}(1+k_j)^p(1+k_jL_j)^{-N}.
\]
The conormal norm here is that of the fixed physical \(B_0\) in its own normalized unit scale; no source Jacobian is lost because (3) is paired directly over that fixed wall. For \(N\ge p\) the right side is \(O(L_j^{-1})\) even if \(k_j\downarrow0\) or \(k_j\to\infty\). This contradiction proves (6). The result controls relative scale for quite general templates; the stronger absolute dimensionless scale estimate for two strictly convex positively curved templates has separate hypotheses. [Exposed intersection theorem, part 3](./pharos/facts/e069ec44db95bf21.md), [convex similarity bounds](./convex-similarity-global-band.md)
