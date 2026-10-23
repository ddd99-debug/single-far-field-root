ADVICE_ONLY — sub76, continuation in the same native home — 2026-10-23 UTC. execution_backend: PHAROS.

**Finding.** On the frozen actual first-H output \(B^+\), the least master-\(X\) dual norm needed to approximate one specified, nonzero, proper-patch density \(a=iq_{B^+}\psi\) within \(\varepsilon\) in a fixed \(H^{-1/2}\) norm is finite for every \(\varepsilon>0\). It has the exact singular-system formula (9) below. A cutoff Green identity and interior quantitative Cauchy stability give the new lower rate
\[
                 p_a(\varepsilon)\ \ge c\,\varepsilon^{-\kappa},
                 \qquad 0<\varepsilon<\varepsilon_0,\quad \kappa>0.       \tag{1}
\]
The constants are fixed-geometry constants specified below; they are not numerical evaluations or uniform renewed-state constants. This is an explicit power in the approximation tolerance, not a sharp two-sided asymptotic.

The patch can be selected so that its **unnormalized actual residual numerator is strictly nonzero**. Nevertheless, dividing any approximating dual by its norm sends that numerator to zero, at least at the rate \(O(\varepsilon^\kappa)\). The ordinary outer transpose is \(O(\varepsilon^{1+\kappa})\), but the forced inner transpose is generally only \(O(\varepsilon^\kappa)\). Every additional paid trace column must also be carried. These tests therefore supply no positive useful numerator at any fixed relative residual tolerance as \(\varepsilon\to0\).

The earlier exact-lift obstruction and qualitative norm divergence are inputs already reported in MASTER_DUAL_LIFT; neither is counted as new progress. Everything newly derived here remains advice, with no fact submission or correctness-gate claim.

**1. Freeze an occupied pair, a physical patch, and the boundary norm.**

Use native ac6edaca56e3ddfa at its actual first output:
\[
 D=D_*,\qquad B=B^+=B_{af},\qquad
 \overline D\Subset B,\qquad
 \mathcal R=\operatorname{Obs}(U_B-U_D),\quad e=\|\mathcal R\|_X>0.
\]
The positive \(h_*\), finite design, full physical fields, complete walls and actual new conormals are frozen throughout this note. In particular \(q_B=\partial_{\nu_B}U_B\), not the observation-wall derivative of \(U_D\). Native9c is used only for its internally proved complete inverse, shape, Green/Poisson and sphere foundations; its generic transversality conclusion is not a hypothesis on \(B\).

Retain exactly
\[
 \|(w,F)\|_X^2=
 \sum_{|\alpha|\le2}\int_{\{50/k<|x|<52/k\}}|\partial^\alpha w|^2\,dx
 +\int_{\mathbb S^2}\bigl(|F|^2+|\nabla_SF|^2+|\nabla_S^2F|^2\bigr)\,d\omega .
                                                               \tag{2}
\]
Every Cartesian multiindex occurs once. The far field is complete complex FF4. The space is used as a real Hilbert space; complex Riesz representatives conveniently describe its real dual. Restricting to the closed space of outgoing observations, or taking norm-preserving extensions to the displayed product, gives the same minimum prices.

For the boundary tolerance fix \(H=H^{1/2}(\Gamma_B;\mathbb C)\), with
\[
 \|g\|_H^2=\bigl(g,(I-\Delta_{\Gamma_B})^{1/2}g\bigr)_{L^2(dS_B)} .
 \qquad H'=H^{-1/2}(\Gamma_B)
\]
has the exact dual norm. This fixed intrinsic norm is a choice for the requested boundary error, not a replacement of (2). Physical area and the actual induced metric are used. Let \(J_H:H\to H'\) be its Riesz identification. Pair a density by
\(\langle g,a\rangle_\Gamma=\int_{\Gamma_B}g\bar a\,dS_B\).

One can select the patch with a nonzero actual numerator, rather than merely assuming that a nonzero density has such a numerator. Put
\[
 T=U_D|_{\Gamma_B},\qquad \Delta F=F_B-F_D,\qquad
 J(y)=\operatorname{Im}\{T(y)\overline{q_B(y)}\}.
\]
The source and optical identities in native edce6d1507222d53, part 1 and part 2, applied to
\(E_B^+T=U_D-U_B\), give
\[
       \int_{\Gamma_B}J\,dS_B
         =\frac{k}{16\pi^2}\|\Delta F\|_{L^2(\mathbb S^2)}^2>0.           \tag{3}
\]
For the sign, insert \(F_{E_B^+T}=F_D-F_B\) in
\(\int T\bar q_B=F_{E_B^+T}(d)
 -i\,k/(8\pi^2)\int F_{E_B^+T}\bar F_B\), and use the two complete optical identities. Strict positivity follows from \(e>0\) and exterior Rellich uniqueness.

Choose \(y_0\) with \(J(y_0)>0\). In an actual outer chart
\(\varkappa(z)=\Psi_{af}Y_0(\theta_0+z_1,\phi_0+z_2)\), take a small disk on which \(J\ge j_0>0\), and set, once and for all,
\[
 \psi(\varkappa(z))=
 \begin{cases}
 \exp[-1/(1-|z|^2/r^2)],& |z|<r,\\
 0,& |z|\ge r,
 \end{cases}
 \qquad a=iq_B\psi .                                                   \tag{4}
\]
Extend by zero outside that proper chart. Shrink \(r\) before varying \(\varepsilon\). This defines an actual smooth density, with \(m=\|a\|_{H'}>0\), and
\[
 N_\psi=-\operatorname{Re}\langle T,a\rangle_\Gamma
       =-\int_{\Gamma_B}J\psi\,dS_B=-n_0,\qquad
 n_0\ge j_0\int_{\Gamma_B}\psi\,dS_B>0.                                \tag{5}
\]
Choose another nonempty wall patch \(\Sigma\) with closure disjoint from \(\operatorname{supp}\psi\). All these choices precede the approximation limit. In the chart, \(dS_B=|\partial_1\varkappa\times\partial_2\varkappa|\,dz\); this Jacobian is not replaced by flat area. No outer transverse-zero premise is needed.

**2. The exact price retains the full sphere source and forced inner pullback.**

Set
\[
 O_Eg=\operatorname{Obs}E_E^+g,\qquad
 T_{DB}g=(E_D^+g)|_{\Gamma_B}.
\]
For \(\lambda(x)=\operatorname{Re}\langle Z,x\rangle_X\), let \(K_B\lambda=a_B\) mean
\[
 \lambda(O_Bg)=\operatorname{Re}\langle g,a_B\rangle_\Gamma,\qquad
 a_B(y)=\langle\operatorname{Obs}P_{B,y},Z\rangle_X,\quad
 P_{B,y}(x)=\partial_{\nu_y}G_B(x,y).                                  \tag{6}
\]
Thus this is approximation of the **full complex trace density**, not approximation of its identically zero action on real outer velocities. Arbitrary complex \(g\) here is a mathematical trace test, not an extra physical control.

The price in this note is
\[
p_a(\varepsilon)=
 \inf\{\|\lambda\|_{X^*}:\|K_B\lambda-a\|_{H'}\le\varepsilon\}.          \tag{7}
\]
For \(\varepsilon\ge m\) this value is zero; the localization limit below uses \(0<\varepsilon<m\).
The full outgoing factorization \(O_D=O_BT_{DB}\) gives, for every such lift,
\[
 a_D=T_{DB}^*a_B,\qquad
 a_D(z)=\int_{\Gamma_B}\overline{P_{D,z}(y)}a_B(y)\,dS_B(y).
\]
Here \(T_{DB}:H^{1/2}(\Gamma_D)\to H^{1/2}(\Gamma_B)\) is bounded, and its transpose is smoothing because the actual walls have positive separation. Consequently an outer error at most \(\varepsilon\) forces an inner error at most \(\|T_{DB}^*\|\varepsilon\) in the chosen inner \(H^{-1/2}\) norm, and at most \(C_{T,j}\varepsilon\) in each fixed inner \(C^j\) norm. These constants are not silently set to one. Every inner wall component is included. There is no inversion, nonresonance assumption, or removal of any bounded-shell kernel.

For completeness the identical price has the following full sphere-source realization. At \(R_s=50/k\), let \(M\) take a trace \(f\in H^{3/2}(S_{R_s})\) to the observation of
\[
 w_f(r\omega)=\sum_{\ell=0}^\infty\sum_{m=-\ell}^{\ell}
 f_{\ell m}\frac{h_\ell^{(1)}(kr)}{h_\ell^{(1)}(kR_s)}Y_{\ell m}(\omega),
 \qquad
 F_{w_f}(\omega)=\sum_{\ell,m}
 \frac{4\pi(-i)^{\ell+1}f_{\ell m}}{k h_\ell^{(1)}(kR_s)}
 Y_{\ell m}(\omega).
\]
All modes, including the low modes, remain. Set
\(\|f\|_{\mathcal H_{R_s}}=\|Mf\|_X\), **with the exact norm (2)**, and
\(\tau_Eg=(E_E^+g)|_{S_{R_s}}\). Then
\[
 \begin{split}
 p_a(\varepsilon)
 &=\min_{\|\tau_B^*\mu-a\|_{H'}\le\varepsilon}
                     \|\mu\|_{\mathcal H_{R_s}^*},\\
 a_B&=\tau_B^*\mu,\qquad
 a_D=\tau_D^*\mu=T_{DB}^*\tau_B^*\mu.                                  \tag{8}
 \end{split}
\]
The equality follows from \(\mu=M^*\lambda\) and extension from the closed isometric image of \(M\). Trace and full outgoing sphere estimates identify \(\mathcal H_{R_s}\) with \(H^{3/2}(S_{R_s})\) up to fixed constants, so the sources belong to \(H^{-3/2}(S_{R_s})\); their price in (8) is still the exact induced dual norm. The physical-area kernel is the transpose of \(P_{B,y}|_{S_{R_s}}\). Neither a bare source \(L^2\) norm nor diagonal spherical weights replace this norm. In particular, (2)'s Cartesian multiindex convention does not justify silently diagonalizing its complete Gram form in spherical harmonics.

**3. Approximation exists, and its least norm has an exact spectral formula.**

The separated-observer operator \(O_B:H\to X\) is compact and injective. Compactness follows from the complete smooth Poisson and FF4 kernels; injectivity follows from uniqueness in the entire physical exterior. Its Hilbert singular system is
\[
 O_Bu_j=\sigma_jv_j,\qquad \sigma_j>0,
\]
where \(u_j\) is complete in \(H\), and \(v_j\) spans \(\overline{\operatorname{Ran}O_B}\). It uses precisely (2) and the fixed boundary norm. Write
\(J_H^{-1}a=\sum_j b_ju_j\).

The finite legitimate duals with Riesz vectors
\[
 Z_N=\sum_{j\le N}(b_j/\sigma_j)v_j
\]
have error squared \(\sum_{j>N}|b_j|^2\) and norm squared
\(\sum_{j\le N}|b_j|^2/\sigma_j^2\). This proves actual feasibility at every positive tolerance. It does not turn the free complex trace probes into physical shape controls.

For \(0<\varepsilon<m\), the constrained minimum in (7) is attained. Its exact value is
\[
 \boxed{\begin{split}
 p_a(\varepsilon)^2
   &=\sum_j\frac{\sigma_j^2|b_j|^2}{(\sigma_j^2+t)^2},\\
 \varepsilon^2
   &=\sum_j\frac{t^2|b_j|^2}{(\sigma_j^2+t)^2},
       \qquad t=t(\varepsilon)>0 .
 \end{split}}                                                        \tag{9}
\]
Indeed, minimize \(\sum|z_j|^2\) under
\(\sum|\sigma_jz_j-b_j|^2\le\varepsilon^2\). A positive multiplier gives
\(z_j=\sigma_jb_j/(\sigma_j^2+t)\); the error is continuous and strictly increasing from zero to \(m\) as \(t\) runs from zero to infinity. The minimizing vector has no component orthogonal to the observation range. Weak compactness and closedness give attainment; the displayed strict feasibility also justifies the multiplier. These are direct Hilbert-space deductions here, not accepted author dual criteria.

An exact alternative useful for a later quantitative audit is
\[
 p_a(\varepsilon)
 =\sup_{g\ne0}
   \frac{\bigl(|\langle g,a\rangle_\Gamma|-\varepsilon\|g\|_H\bigr)_+}
        {\|O_Bg\|_X}.                                                \tag{10}
\]
Necessity is duality. Sufficiency follows by separating \(a\) from the weakly compact convex sum \(K_B(M\,\overline B_{X^*})+\varepsilon\overline B_{H'}\). Complex phase rotation of \(g\) supplies the absolute value.

No singular values or coefficients have been computed or replaced by those of a spherical obstacle.

**4. A power lower rate on this frozen \(B^+\).**

This step adds quantitative content to the previous qualitative report. It uses the interior Cauchy estimate of Alessandrini–Rondi–Rosset–Vessella (ARRV), not a transplantation of a bounded nonresonant Runge inverse.

For any lift in (6), define on
\[
                 \Omega=\{|y|<49/k\}\setminus\overline B
\]
the complete adjoint field
\[
 v_\lambda(y)=
 \left\langle\left(G_B(\cdot,y)|_A,\,
                         U_B(y;-\cdot)\right),Z\right\rangle_X .
                                                                         \tag{11}
\]
It solves \((\Delta+k^2)v_\lambda=0\) throughout \(\Omega\), is zero on the entire \(\Gamma_B\), and has material normal derivative \(a_B\). The kernel's auxiliary directions in the FF4 component are mathematical Green identities, not additional measured data. Observer separation and native9c's fixed complete inverse give
\[
 v_\lambda\in H^1(\Omega),\qquad
 \|v_\lambda\|_{L^2(\Omega)}\le C_s\|\lambda\|_{X^*}.                    \tag{12}
\]
One admissible \(C_s\), before the fixed scaling conversion in ARRV, is
\[
 \left(\int_\Omega
   \left\|\left(G_B(\cdot,y)|_A,U_B(y;-\cdot)\right)\right\|_X^2dy
       \right)^{1/2}.
\]
The analogous first-\(y\)-derivative kernel bound gives \(H^1\) membership. These constants contain the actual full inverse and every derivative in (2); no smallness or state-uniform estimate is assumed.

The essential extra step is a **stable test of the boundary density from a separated annulus**. Choose a fixed real radial \(\chi=1\) on \(|x|\le45/k\), \(\chi=0\) on \(|x|\ge46/k\), with
\(K=\operatorname{supp}\nabla\chi\Subset\{45/k<|x|<46/k\}\).
For every \(g\in H\), use \(u_g=E_B^+g\) and \(\phi=\chi u_g\). Green's identity in \(\Omega\) gives
\[
 \langle g,a_B\rangle_\Gamma
      =\int_K\overline{v_\lambda}\,[\Delta,\chi]E_B^+g\,dx,
 \qquad [\Delta,\chi]u=2\nabla\chi\cdot\nabla u+(\Delta\chi)u.            \tag{13}
\]
At the inner wall the fluid normal is \(-\nu_B\); \(v_\lambda=0\) there. Both \(\phi\) and its derivatives vanish near the truncating sphere. Thus no unrecorded outer flux is discarded. Smooth approximation extends the identity to \(g\in H\). The complete outgoing solver supplies the finite constant
\[
 C_\chi=\|[\Delta,\chi]E_B^+\|_{H\to L^2(K)},\qquad
              \|a_B\|_{H'}\le C_\chi\|v_\lambda\|_{L^2(K)}.             \tag{14}
\]
This avoids a quantitative continuation to an unknown boundary trace, an analytic reflection of the wall, or an inverse in the intervening bounded shell.

Now suppose \(\|a_B-a\|_{H'}\le\varepsilon\). Since \(a=0\) on \(\Sigma\), restriction to the dual of supported \(H^{1/2}\) tests gives a Cauchy-data bound \(C_\Sigma\varepsilon\) there. The value trace is exactly zero. The sign change to the fluid normal does not affect this bound. At the critical half order the local trace space is the one inherited from supported global traces, not an unjustified zero extension with an intrinsic patch norm. Equivalently, with a buffered patch and any test \(\varphi\) used in ARRV's extension construction,
\[
 \left|\int_\Sigma a_B\,\overline\varphi\,dS_B\right|
 =\left|\langle r_\varepsilon,\varphi|_{\Gamma_B}\rangle\right|
 \le C\varepsilon\|\varphi\|_{H^1}.
\]
Here the trace is supported in \(\Sigma\) and the harmless conjugation depends on pairing convention. This is precisely the small boundary functional used in ARRV Theorem 6.2, equations (6.27)–(6.30), and also gives (15) directly through that proof.

Choose once a connected open \(G\Subset\Omega\) containing \(K\) and a thin interior path to a ball near an interior point of \(\Sigma\). Its clearance \(t_*>0\), the size \(\rho_1>0\) of that boundary chart, its Lipschitz constants and the path all remain fixed. Such a set exists: the complete truncated exterior is connected, and each compact path has positive clearance. It is not a path through material. Take \(t_*\) small enough for ARRV's local scale condition and its required distance from the chosen boundary point.

ARRV Theorem 1.7 applies with principal matrix \(I\), zero-order term \(k^2\), zero forcing, zero Dirichlet data on \(\Sigma\), and conormal data in \(H^{-1/2}(\Sigma)\). Apply it to real and imaginary parts. It yields, after the fixed conversions from the paper's dimensionally normalized norms,
\[
 \|v_\lambda\|_{L^2(K)}
 \le C_u(C_\Sigma\varepsilon)^\vartheta
              (C_s\|\lambda\|_{X^*}+C_\Sigma\varepsilon)^{1-\vartheta},
                       \qquad 0<\vartheta<1.                          \tag{15}
\]
This theorem permits the positive Helmholtz potential and does not require nonresonance. Its chain estimate allows a choice
\[
 0<\vartheta\le
 \min\{1/2,\alpha^{C_2|\Omega|/t_*^3}\},\quad 0<\alpha<1,
                                                                         \tag{16}
\]
where \(\alpha,C_2\) are the coefficient constants in that theorem. Taking the displayed minimum itself is permitted after weakening the theorem's exponent. Its proof uses finitely many interior three-sphere steps. This is a geometry-dependent exponent, not a computed number. [ARRV, arXiv:0907.2882v1, Theorem 1.7, (1.35)–(1.37); Theorem 5.1 and its proof; §6](https://arxiv.org/pdf/0907.2882v1).

Combining (14)–(15) with \(\|a_B\|_{H'}\ge m-\varepsilon\), and putting
\(C_0=C_\chi C_uC_\Sigma^\vartheta\), proves the explicit inequality
\[
 \boxed{\quad
 p_a(\varepsilon)\ge
 \frac1{C_s}
       \left(\frac{m-\varepsilon}{C_0}\right)^{1/(1-\vartheta)}
       \varepsilon^{-\vartheta/(1-\vartheta)}
       -\frac{C_\Sigma}{C_s}\varepsilon,\qquad 0<\varepsilon<m .
 \quad}                                                               \tag{17}
\]
Hence (1) holds, with \(\kappa=\vartheta/(1-\vartheta)>0\), after fixing
\(\varepsilon_0<m/2\) so the last term is absorbed. All constants are independent of \(\varepsilon\) on this frozen actual body and patch.

The roles of the constants are concrete:

| Constant or datum | What it retains |
|---|---|
| \(m,n_0,\psi,\Sigma\) | Actual \(q_B,T\), physical chart/area, support and nonzero flux pairing |
| \(C_s\) | Full Green plus FF4 source kernel in the exact master norm |
| \(C_\chi\) | Complete fixed-body outgoing inverse on all boundary traces |
| \(C_\Sigma\) | Restriction, physical chart and normalized trace-norm conversions |
| \(t_*,\rho_1,\alpha,C_u,C_2\) | Actual fluid path, local wall geometry and quantitative Cauchy propagation |
| \(T_{DB}^*\) | All inner geometry, including its channels and retained resonant mechanisms |

This pays a power-type lower rate without a numerical source/spectral calculation. It does not pay a sharp exponent, a matching upper rate, or a uniform estimate as a channel, chart, patch size or gap degenerates. No homogeneous continuation of \(U_B\) or the adjoint into material is assumed. ARRV's auxiliary extension is an inhomogeneous mathematical construction whose source is controlled by the Cauchy discrepancy. The auxiliary cutoff radii do not change the observer (2).

**5. Normalize the legitimate lifts and retain every transpose component.**

Let \(\lambda_\varepsilon\) be any admissible lift, including the minimizer in (9), and write
\[
 a_B^\varepsilon=a+r_\varepsilon,\quad
 \|r_\varepsilon\|_{H'}\le\varepsilon,\quad
 M_\varepsilon=\|\lambda_\varepsilon\|_{X^*},\quad
 \widehat\lambda_\varepsilon=\lambda_\varepsilon/M_\varepsilon.
\]
Equation (17) implies \(M_\varepsilon\ge c\varepsilon^{-\kappa}\). Exactly,
\[
 a_D^\varepsilon=T_{DB}^*a+T_{DB}^*r_\varepsilon,\qquad
 \lambda_\varepsilon(\mathcal R)
       =-\operatorname{Re}\langle T,a+r_\varepsilon\rangle_\Gamma
       =-n_0+O(\|T\|_H\varepsilon).                                  \tag{18}
\]
The identity for the numerator uses the actual outgoing equality
\(\mathcal R=-O_BT\). It includes the full annular and FF4 residual. In particular
\[
 |\widehat\lambda_\varepsilon(\mathcal R)|
   =\frac{n_0+O(\|T\|_H\varepsilon)}{M_\varepsilon}
   =O(\varepsilon^\kappa),                                           \tag{19}
\]
although the unnormalized numerator tends to the strictly nonzero value in (5). For a target normalized by \(e\), divide the same expression by the fixed positive \(e\).

The ordinary physical derivative is
\[
 L(f_D,f_B)=O_D(q_Df_D)-O_B(q_Bf_B),\qquad f_D,f_B\text{ real}.
\]
Multiplication and transpose norms below are on the fixed physical walls. For \(H^{1/2}\) velocity norms, or any specified stronger control norm with a bounded embedding into those trace spaces, the complete estimates are:

| Component | Before dual normalization | After division by \(M_\varepsilon\) |
|---|---|---|
| Outer full trace density | \(a+r_\varepsilon\) | \(O(\varepsilon^\kappa)\) in \(H^{-1/2}\) |
| Forced inner full trace density | \(T_{DB}^*a+O(\varepsilon)\) | \(O(\varepsilon^\kappa)\) in \(H^{-1/2}\), and in every fixed \(C^j\) by separation |
| Ordinary outer transpose | \(-\operatorname{Re}(q_B\overline{r_\varepsilon})\) | \(O(\varepsilon^{1+\kappa})\) in the real velocity dual |
| Ordinary inner transpose | \(d_D+O(\varepsilon)\), \(d_D=\operatorname{Re}(q_D\overline{T_{DB}^*a})\) | \(d_D/M_\varepsilon+O(\varepsilon/M_\varepsilon)=O(\varepsilon^\kappa)\) |
| Already authorized inner phase trace \(ir/\bar q_D\) on a fixed nonzero patch | \(\operatorname{Im}(T_{DB}^*a/q_D)+O(\varepsilon)\), paired with real \(r\) | \(O(\varepsilon^\kappa)\) in its specified profile dual |
| Each paid coupled trace column \(O_DA_Du-O_BA_Bu\) | \(A_D^*T_{DB}^*a-A_B^*a+O(\varepsilon)\) | Its full limiting transpose divided by \(M_\varepsilon\), hence \(O(\varepsilon^\kappa)\) when the fixed trace maps are bounded |

The phase row is conditional on that column already being physically authorized and bounded; it grants no new control. In the last row \(A_D^*,A_B^*\) mean real transposes on the specified control space. A zero-mean restriction projects its displayed dual onto the corresponding quotient and preserves these bounds. Any finite scalar tuning column is a case of the last row, with its actual complete trace retained. When a physical chart turns an ambient velocity into a normal velocity, the actual normal factor and surface Jacobian multiply these functionals; their fixed norms enter the constants. No wall zeros or hidden components are deleted. Uniformity for an \(\varepsilon\)-dependent unbounded family of control maps is not asserted.

Thus smallness of the normalized **outer** transpose cannot be read as smallness of a complete physical annihilator at the same rate. Whether the limiting \(d_D\), and any additional limiting transpose rows, vanish is precisely a separate kernel question; it is not settled here or borrowed from R50. All bounded complete transpose components tend to zero after normalization because their unnormalized densities converge, but so does the actual numerator.

For a fixed relative target tolerance \(0<\eta<1\), take the sign of the dual giving a positive residual pairing. The useful numerator in the physical dual-price inequality is
\[
 \frac{n_0+O(\|T\|_H\varepsilon)}{M_\varepsilon}-\eta e,
                                                                         \tag{20}
\]
which is negative for all sufficiently small \(\varepsilon\). The equivalent unnormalized numerator is \(n_0+O(\varepsilon)-\eta eM_\varepsilon\). No physical lower bound follows from such negative numerators.

This does not rule out a differently coordinated limit in which the physical target tolerance also goes to zero. That would require
\(\eta_\varepsilon e M_\varepsilon<n_0+O(\varepsilon)\) and an estimate on the **whole** transpose, together with the legitimate lifts. The lower bound (17) alone supplies no upper control of \(M_\varepsilon\) for that purpose. This note makes no target-price conclusion assigned to adjointR4.

**6. What is still unpriced.**

There is now an explicit power-type lower divergence rate (17), so the remaining issue is more specific than “quantitative unique continuation is missing.” For a sharp or numerically usable least-norm law on this actual \(B^+\), the concrete missing estimate is the distribution of this actual target in the actual singular system:
\[
 E_a(s)=\left(\sum_{\sigma_j\le s}|b_j|^2\right)^{1/2},
 \qquad
 W_a(s)=\left(\sum_{\sigma_j>s}\frac{|b_j|^2}{\sigma_j^2}\right)^{1/2}.
\]
They give the checkable bounds
\[
 p_a(\varepsilon)\ge
        \sup_{s>0}\frac{(E_a(s)-\varepsilon)_+}{s},
 \qquad
 E_a(s)\le\varepsilon\ \Longrightarrow\
        p_a(\varepsilon)\le W_a(s).                                  \tag{21}
\]
The first is projection of any feasible approximation onto the small-singular-value subspace; the second is the full spectral cutoff lift. A singular-value decay estimate alone is insufficient: the coefficients of \(iq_B\psi\) matter. No estimate for \(E_a,W_a\) on \(B_{af}\) is supplied by the prior ledger or by nativeac6.

For numerical values in (17), the remaining data are bounds for the displayed full-kernel constants \(C_s,C_\chi\), the actual patch/connection geometry and ARRV constants. They have been specified, not computed. The current result is valid with those fixed finite constants; a numerical exponent or uniform next-state price must not be reported from it.

The next physical-use estimate would additionally have to keep a positive quantity in (20) and control every row in the table. The present proper-patch localization family does not supply that at fixed relative accuracy. Neither physical unreachability, an optimal correction-cost lower bound, nonconstant-kernel exclusion, nor a failure of renewal is claimed.

**Sources and attached records.** Native 9c6765dbbdd8695f supplies the complete fixed-domain operator mechanisms; native edce6d1507222d53 supplies the original source/optical identities; native ac6edaca56e3ddfa supplies the actual positive-residual first output and exact \(X\) norm. New deductions (7)–(21) have not been verified as project facts. The previously read primary ledger is preserved in full. The only new primary paper followed is ARRV, reached through Proposition 3.3 of [Rüland–Salo](https://users.jyu.fi/~salomi/pub/Classical_Runge_L12.pdf); the latter's bounded nonresonant Runge theorem is not an input.

Attached: [complete read and scope ledger](DUAL_LOCALIZATION_PRICE_SOURCES/READ_LEDGER.md), [source hashes](DUAL_LOCALIZATION_PRICE_SOURCES/SOURCE_HASHES.sha256), [output hashes](DUAL_LOCALIZATION_PRICE_SOURCES/OUTPUT_HASHES.sha256), and the preserved [previous report](DUAL_LOCALIZATION_PRICE_SOURCES/PRIOR_MASTER_DUAL_LIFT_ADVICE.md) with its complete source-ledger directory. No actors, Goal calls, credential access, private-memory access, mathematical computation, frozen-output changes or external publication were used.
