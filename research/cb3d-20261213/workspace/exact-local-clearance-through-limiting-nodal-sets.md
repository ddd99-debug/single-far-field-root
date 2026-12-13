# Exact clearance of both physical walls in a limiting common fluid, including its nodal set

## Statement

Fix distinct matching pairs of original three-dimensional CB obstacles, allowed to vary with \(j\), under a single coefficient-one plane at \(k_j\to k>0,\ d_j\to d\). Let \(U_{ij}\) be the true fields extended by zero on the respective full changing materials \(C_{ij}\), \(E_j\) the unbounded common fluid, \(W_{ij}=G_{ij}\setminus\bar E_j\). No agreement is imposed within hidden components. Let \(V\) be open. Suppose locally on \(V\)
\[
 U_{ij}\longrightarrow U_i\quad\text{in }L^2,\qquad
       |(W_{1j}\cup W_{2j})\cap L|\to0\quad\text{for each compact }L\Subset V,
\]
where \(U_i\) are free Helmholtz solutions at \(k\), neither identically zero on any connected component of \(V\). Then
\[
                  L\subset E_j\quad\text{for all sufficiently large }j
                  \quad\text{for every compact }L\Subset V.              \tag{1}
\]
In particular neither material, its wall nor hidden fluid can approach **any** compact subset of \(V\), including regular vortex lines, singular zeros and complete nodal sheets of the limiting fields. The conclusion is geometric clearance, not only convergence in measure, capacity, or field norm. No convergence rate, bound on curvature, or prior smoothness of the limiting nodal strata is assumed.

For an application, take a fixed housing for the changing pairs and limiting configurations \(D_{10},D_{20}\), each a finite union of separated smooth solid components with connected own exterior. Suppose on each corresponding side that every interior compact has uncovered volume tending to zero and every compact in its own limiting fluid has intersection with the changing material of Newtonian capacity tending to zero. Let \(E_0\) be the unbounded component of the joint limiting fluid and \(H_0=\mathbb R^3\setminus E_0\). Then every compact subset of \(E_0\) eventually lies in \(E_j\). In particular every connected Hausdorff limit of the closed material of side \(i\) must contain \(\bar D_{i0}\) and lie entirely within \(H_0\). If the solid components of either side occupy two different connected components of \(H_0\), there are **no** distinct exactly matching connected pairs for sufficiently large \(j\). This excludes vanishing-capacity connections between separated groups of physical components even when all the original components of the two configurations differ and the limiting physical field has zeros on every candidate separator. The components, frequency, incident direction and common data of the limiting configurations can otherwise be arbitrary. The general CB problem remains open.

## Proof

We use the exact full-wall Kato measure inequality from [the verified hidden-volume proof](hidden-common-fluid-volume-and-core-field-recovery.md), derived there from the [verified visible-wall flux inequality](visible-flux-capacitary-reconnection.md). For any common real projection write \(u_i\) for the zero-extended true quadrature at one index, \(w_i=\mathbf1_{W_i}u_i\) and \(L_t=\Delta+t^2,\ t=k_j\). These are continuous functions, including on region boundaries. In distributions,
\[
 L_t|w_i|\ge0,\qquad |L_tu_i|\le L_tf_i,\qquad
                       f_i=2|w_i|+|w_{3-i}|.                         \tag{2}
\]
Indeed the comparison fields have homogeneous zero traces on each retained chamber, and the absolute exposed wall conormal is bounded by the sum of both chamber absolute-value sources. Formula (2) holds for every quadrature, with the same projection used on the right. The proof below applies it to possibly different chosen projections for the two sides.

**Fixing the scale and a nonzero derivative.** Near an arbitrary \(x_0\in V\), take a ball \(B_{5r}(x_0)\Subset V\), shrinking \(r>0\) as needed below, with \(5r\sup_j k_j<1\) after discarding an initial finite set. On each side choose a real quadrature \(u_i^*\) of \(U_i\), a unit vector \(e_i\), and an integer \(m_i\ge0\) such that
\[
       |\partial_{e_i}^{m_i}u_i^*|\ge 3c>0 \quad\text{on }B_{4r}.
                                                                    \tag{3}
\]
A nonzero analytic Helmholtz germ has a first nonzero homogeneous Taylor polynomial, nonzero on some real direction, giving such a derivative; at a nonzero value choose order zero. At least one real quadrature has a nonzero germ on each side by hypothesis. The complex fields are locally bounded uniformly in \(j\) and the zero extensions converge locally uniformly to \(U_i\) on \(V\). For clarity, this intermediate assertion already follows without (3). Lifting the subsolutions \(|w_i|\) by the positive factor \(e^{ts}\) to subharmonic functions in four dimensions gives local \(L^2\)-to-sup estimates. The local squared masses of \(w_i\) tend to zero by strong \(L^2\) convergence of \(U_{ij}\) and small volume of \(W_{ij}\). For each real quadrature and fixed free limiting value \(u\), lift instead \(f_i+b\pm(u_i-u)\), with \(b=t^{-2}|t^2-k^2|\sup|u|\) on the ball. These are subharmonic after lifting by (2). Their upper ball mean bounds tend to zero, and their maximum dominates \(|u_i-u|\). This gives the local uniform convergence just used. The factor here and below is evaluated on bounded intervals of the additional real coordinate.

**Exponential smallness inside a comparison region of small volume.** On concentric balls \(B_R,B_{R-h}\subset B_{4r}\), let \(\delta>0\) be an upper bound for \(|(W_{1j}\cup W_{2j})\cap B_R|\). Let \(M\) be one uniform upper bound for the absolute physical quadratures on \(B_{4r}\). For fixed phase and either side, the four-dimensional mean inequality on a ball of radius \(\rho\) around \((x,0)\) gives
\[
 |w_i(x)|\le C\rho^{-3}\int_{B_\rho(x)}|w_i|\,dy
            \le C\rho^{-3}\delta\sup_{B_\rho(x)}|w_i|,
                   \qquad B_\rho(x)\subset B_R,\ \rho\le r.
\]
The constant is uniform since \(t\rho\le1\). Take \(\rho=b_0\delta^{1/3}\) with fixed \(b_0\) large enough to make the last factor at most \(1/2\). Applying successively between nested balls gives, whenever \(\delta\) is sufficiently small,
\[
          \sup_{B_{R-h}} |w_i|\le 2M\,\exp[-c_0h/\delta^{1/3}].      \tag{4}
\]
The integer part of \(h/\rho\) only changes the prefactor. The continuous field is zero off the open set \(W_i\); its possible geometric boundary has value zero and hence does not affect this volume estimate. The constants work for both phases used in (3) and for their matching projections on the other side in (2).

**Comparison with true free solutions on shrinking balls.** For any radius \(s\le3r\) used below, denote by \(H_{i,s}\) the real solution of \(L_t H=0\) in \(B_s(x_0)\) with boundary value the chosen physical \(u_i\). This is well posed since \(ts<1\). It is continuous on the closed ball for the continuous boundary data, smooth in its interior, and the maximum principle applies to the sign convention \(L_tg\ge0\) under zero boundary upper bounds because \(\lambda_1(B_s)>t^2\). One can also divide by the positive comparison function \(j_0(t|x-x_0|)/j_0(ts)\) whose boundary value is one and whose supremum is uniformly bounded. The functions \(f_i\pm(u_i-H_{i,s})\) satisfy \(L_tg\ge0\) by (2), with boundary values \(f_i\). Comparison with this explicit positive solution gives
\[
        \|u_i-H_{i,s}\|_{L^\infty(B_s)}\le C\sup_{\partial B_s} f_i.   \tag{5}
\]
The solutions for a single given \(j\) and all these radii use exactly the same \(t\).

Set \(\delta_0=|(W_{1j}\cup W_{2j})\cap B_{4r}|\) at that index. If it is zero its open portions already miss this ball. Otherwise take \(j\) sufficiently large that it is positive and as small as needed. At the initial radius \(s_{-1}=3r\), (4) and (5) give error \(\epsilon_{-1}=C M e^{-c r/\delta_0^{1/3}}\). The initial free solutions \(H_{i,3r}\) converge in \(C^{m_i}(B_{2r})\) to \(u_i^*\): they converge uniformly to \(u_i^*\) on \(B_{3r}\) by (5) and the local convergence established above, and free Helmholtz interior estimates with \(t\to k\) imply convergence of derivatives on the smaller ball. Thus for large \(j\) (3) holds there with \(2c\) for these initial solutions.

Write \(R_0=2r,\ \delta_n=\delta_0^{\,2^n},\ h_n=\delta_n^{1/6},\
 s_n=R_n-h_n/2,\ R_{n+1}=R_n-h_n\). Lengths are in any fixed coordinate unit; all smallness bounds may depend on \(r\) in those units. For small \(\delta_0\), \(\sum h_n<r/2\). We prove inductively
\[
             |(W_{1j}\cup W_{2j})\cap B_{R_n}|\le\delta_n.            \tag{6}
\]
Given (6), (4) gives \(\sup_{B_{s_n}}|w_i|\le C M e^{-c_1\delta_n^{-1/6}}\) for each required phase. Write \(\epsilon_n=C' M e^{-c_1\delta_n^{-1/6}}\) with the constant enlarged so (5) bounds \(\|H_{i,s_n}-u_i\|_{\infty,B_{s_n}}\) by \(\epsilon_n\) as well. For the difference between two consecutive free solutions the sup on \(B_{s_n}\) is bounded by \(\epsilon_{n-1}+\epsilon_n\). Because both satisfy the same free equation, scale-invariant interior estimates give
\[
 \|\partial_{e_i}^{m_i}(H_{i,s_n}-H_{i,s_{n-1}})\|_{\infty,B_{R_{n+1}}}
          \le C_i h_n^{-m_i}(\epsilon_{n-1}+\epsilon_n).              \tag{7}
\]
These estimates follow also by the four-dimensional harmonic lift and the usual ball derivative bounds. The entire series of upper bounds in (7) is \(o(1)\) as \(\delta_0\downarrow0\), uniformly in the number of induction steps. For \(n\ge1\), \(h_n=\delta_{n-1}^{1/3}\), so an exponential in \(-\delta_{n-1}^{-1/6}\) dominates every one of these fixed powers; the term can be bounded by \(\delta_n\) for all sufficiently small \(\delta_0\). The initial \(n=0\) term obeys the same smallness by the separate \(\epsilon_{-1}\) bound. Thus on the nested \(B_{R_{n+1}}\) both new free solutions keep the lower derivative bound \(c\), by telescoping (7) starting from the initial radius. It is essential here that \(h_n\) is chosen from the prescribed upper bounds \(\delta_n\), not from the possibly much smaller actual remaining volume.

On \(W_{ij}\cap B_{R_{n+1}}\) one has \(|H_{i,s_n}|\le C\epsilon_n\) by (4),(5), because there \(u_i=w_i\). For any function with an \(m\)-th directional derivative bounded away from zero on a ball, the measure of the sublevel set \(|H|\le b\) is bounded by \(C b^{1/m}\) for \(m\ge1\), with constants depending on the derivative lower bound, dimension, order and a fixed upper bound on the ball radius. Slice in that direction; from an interval sublevel set of length in measure \(\ell>0\) select \(m+1\) points separated by \(c_m\ell\), e.g. successively excluding intervals around earlier points. The divided difference is at most \(C_m b/\ell^m\), whereas the mean value theorem gives modulus at least \(c/m!\). Integrate over the transverse disk. For \(m=0\) the sublevel set is empty when \(b<c\). Apply this to the two new free solutions and their respective directions. Both volumes together are at most \(C\epsilon_n^{1/\max(1,m_1,m_2)}\) for small \(\delta_0\). This is bounded by \(\delta_n^2=\delta_{n+1}\), closing the induction. All choices of thresholds are uniform in \(n\).

Because \(B_{3r/2}\) lies in every \(B_{R_n}\), (6) implies that its intersection with both open \(W_{ij}\) is empty already at this fixed sufficiently large index \(j\). This completes the iteration without passing to an additional limit in the geometries. If initially \(\delta_0=0\), the same conclusion holds immediately.

**Removing materials and inaccessible fluid.** On a ball where both \(W_{ij}\) are absent, (2) says both real and imaginary zero extensions of each physical total solve the free equation there distributionally; hence each is analytic. None of the complex solutions can be identically zero on \(B_r(x_0)\) for large \(j\) because of convergence to a nonzero germ there. Therefore no open actual material intersects that ball. By openness of the ball and closure from the material interior its complete wall is absent as well, after shrinking if desired. The resulting ball is in the joint fluid. A connected ball disjoint from the two walls belongs to a single component of the joint fluid. A bounded such component's interior is disjoint from \(\bar E_j\) and is in both \(W_{ij}\), which is impossible here. Thus a neighborhood of \(x_0\) belongs to \(E_j\) for all sufficiently large \(j\). Finite covering proves (1).

For the application, the local volume/capacity conditions give Mosco convergence on each side in an enclosing ball by compactly supported Dirichlet test recovery and the three-dimensional Sobolev inequality; connectedness of each limiting own exterior gives convergence of the fields in local \(L^2\) to its nonzero true limiting field. On compacts of the unbounded common fluid \(E_0\), the two fields coincide by Rellich and \(|L\setminus E_j|\to0\): cover \(L\) by finitely many thick tubes coming from infinity inside \(E_0\); the area of tube parameters whose longitudinal path hits either material is bounded by a constant times the sum of the two local capacities by the one-dimensional supremum inequality along fibers. These details are also in [the independently reviewed visible flux proof](visible-flux-capacitary-reconnection.md) and [the local uniform estimate](local-uniform-exclusion-and-physical-reconnection.md). Now apply (1). Compactness of the housing supplies Hausdorff limits of the nonempty material closures. Their connectedness follows from that of each approximating body; coverage in volume of every interior compact forces them to contain each corresponding limiting solid closure. Equation (1) confines them to \(H_0\). A connected set in \(H_0\) cannot meet two distinct connected components of \(H_0\), proving the obstruction.
