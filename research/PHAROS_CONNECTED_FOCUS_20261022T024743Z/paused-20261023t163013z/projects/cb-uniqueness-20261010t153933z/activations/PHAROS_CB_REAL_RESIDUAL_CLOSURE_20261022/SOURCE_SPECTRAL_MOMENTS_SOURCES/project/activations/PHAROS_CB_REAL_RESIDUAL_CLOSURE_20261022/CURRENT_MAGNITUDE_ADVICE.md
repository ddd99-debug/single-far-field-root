# Signed source magnitude at the frozen first output

ADVICE_ONLY — sub84, 2026-10-23. All new deductions below are advice, not native facts. The fixed instance is exactly ac6edaca56e3ddfa's first output. No parameter, source, graph, root, observation norm or solver is replaced.

**The new source-specific signed coefficient is**
\[
 \sigma^2 N(\bar\theta)-\frac{\sigma^3}{4}N'(\bar\theta),
 \qquad \sigma=2\pi/n,\quad \bar\theta=\theta_*+\pi.                 \tag{1}
\]
Here \(N\) is the explicit squared leading-current integral in (11), made from the original housing Poisson column, its linked passive derivative and the old physical conormal. It is not a norm of the unknown current. The azimuthal part of the shifted deletion cancels in this particular pairing; its meridional part in (1) remains. Equations (18)–(21) give a signed interval, a norm lower bound and a source upper bound for the **actual frozen** current, including the complete physical error. They give a finite test against the cubic allowance. The available native qualifications do **not** prove that test positive, or put the actual current below the allowance. In particular, nonzero leading observed field does not supply \(N>0\).

This is more information than a target-dependent constant, but is not a demonstrated affordable correction or an outer-only obstruction. It is separate from sub73's actuator problem and phaseR5's Gevrey price.

**Frozen notation and full source.** Use \(s\ge4\) for the Sobolev order, and \(\sigma\) for the grid spacing; these must not be confused. Let \(\Sigma_0=\partial B_0\), \(\Sigma=\partial B_a\), and \(Y_a(x)=x+af(x)\nu_0(x)\) be the already executed graph. Put
\[
 q=\partial_N U_{B_a},\quad z=-U_D|_\Sigma,\quad
 c=\partial_NU_D=q-\Lambda_Bz,\quad J_c=\Im(z\bar c),\quad
 e=\|\operatorname{Obs}_X E_Bz\|_X>0.                              \tag{2}
\]
Both \(E_B,\Lambda_B\) are the **current complete** outgoing operators. The master \(X\) is \(H^2(50/k<|x|<52/k)\oplus H^2(S^2)\), with complete complex FF4. Physical area is used throughout. The preassigned \(k,d\), unit plane, legal complete CB bodies, positive gap, routes, all six roots and positive \(h\) stay fixed.

On the original housing \(\Gamma_\delta\), write \(g=W_0|_{\Gamma_\delta}\), \(H_0=E_\delta(\Re g,\Im g,\cos\phi)\), \(c_0=(1,i,0)^T\), and \(E=H_0c_0=E_\delta g=W_0-U_C\). Ordinary far field is denoted by infinity; FF4 is \(4\pi\) times it. For a three-column field \(H\), set
\[
 b(H)=4\pi H^\infty(-d),\quad G(H)=(H^\infty)^*H^\infty,\quad
 \rho(H)=-\frac{\Im(c_0^*b(H))}{k\|H^\infty c_0\|^2}.
\]
Thus \(\rho(H_0)=1\), \(c_n=\rho(H_n)c_0\), and \(U_n=U_C+H_nc_n\). This is a passive comparison field, with no fictitious sound-soft wall assigned to it.

The exact actual source is
\[
\begin{split}
 &t_h=h^3e^{-\mu_{\rm ch}/h},\quad \widehat H_h=w_h/t_h,\quad
 c_h=(A_n-ik\widehat G_h)^{-1}\widehat b_h,\\
 &\widehat G_h=(\widehat H_h^\infty)^*\widehat H_h^\infty,\qquad
 \widehat b_h=4\pi\widehat H_h^\infty(-d),\\
 &\eta_h=\nu_{\rm bg}+\sum_{j=1}^3c_{n,j}(\mu_{h,j}-\mu_{n,j})
                     +\sum_{j=1}^3(c_h-c_n)_j\mu_{h,j},\\
 &V=U_D-U_n=E_\delta\eta_h,\qquad
 c_h-c_n=(A_n-ik\widehat G_h)^{-1}(\delta b+ik\delta Gc_n).
                                                                    \tag{3}
\end{split}
\]
Here \(\nu_{\rm bg}=\operatorname{Tr}(v_h^{\rm bg}-U_C)dS\), and \(\mu_{h,j}\) are the complete normalized physical aperture measures. The complex masses and their zero-mass spreads remain. Formula (3) retains the original linked load, every Gram entry, all three actual coefficients, the complementary field and full inverse. The comparison's zero third coefficient does not set \((c_h)_3\) to zero.

For later error prices, the corrected priceR6 functional is
\[
\begin{split}
 I(L)&=L_{\rm bg}+\delta L^Tc_n+
 (L_n+\delta L)^T(A_n-ik\widehat G_h)^{-1}
                                      (\delta b+ik\delta Gc_n),\\
 |I(L)|&\le {\cal E}(L)
 =C_{\rm bg}a_0(L)h^3+\epsilon(L)C_c+
                         (|L_n|_2+\epsilon(L))e_c,\\
 \epsilon(L)&=\sqrt3\,[a_0(L)e_{\rm mass}
                           +a_1(L)d_{\rm ap}M_{\rm TV}],\qquad
 e_c=\frac{2(\Delta_b+k\Delta_GC_c)}{kg_K}.                       \tag{4}
\end{split}
\]
The transposes in \(I\) are bilinear. The already paid \(E_+\) satisfies
\[
 \|\operatorname{Obs}_{Y_+}V\|\le E_+,\quad
 E_+\le \sigma^2\ell\min(\eta_{\rm angle}/32,1/64),\quad
 c_-\ell\sigma^2\le e\le c_+\ell\sigma^2,                         \tag{5}
\]
where \(c_-=(47/64)(1-\eta_{\rm angle}/16)\) and \(c_+=1+\eta_{\rm angle}/16\). At each fixed derivative order,
\(\|V\|_{C^j(K_\delta)}\le L_jE_+\), using separated complete Poisson kernels and the positive native kernel moduli. These \(L_j\) are forward bounds, not ratios involving \(J_c\); they may be large.

**The shifted deletion and its passive response.** Define the entire source-column map
\[
 {\cal D}(\theta,\phi)
 =J_\delta(\theta)P_{\delta,Y_\delta(\theta,\phi)}
                    (\Re g(\theta),\Im g(\theta),\cos\phi)^T,
 \quad D={\cal D}(\bar\theta,\pi),\quad
 D_1=(\partial_\theta+\partial_\phi){\cal D}(\bar\theta,\pi).
\]
The actual deleted node is \((\bar\theta-\sigma/2,\pi-\sigma/2)\). With the surviving row perturbations and feedback unchanged,
\[
\begin{split}
 Q_n&=H_n-H_0+\sigma^2D\\
 &=(H_{\rm raw}-H_0)+\sigma^2(D-D_{\rm raw,n})
             +\sum_{p\ne p_0}P_{\delta,y_p}\epsilon_p^T+H_{\rm fb},\\
 Q_n&=\frac{\sigma^3}{2}D_1+\widetilde Q_n.                      \tag{6}
\end{split}
\]
This is the corrected R6 formula. The exact shift is
\(\frac{\sigma^3}{2}\int_0^1(\partial_\theta+\partial_\phi)
{\cal D}(\bar\theta-t\sigma/2,\pi-t\sigma/2)\,dt\).
It has not been discarded.

For any fixed product source norm \({\cal N}_j\) controlling \(C^{j+1}(K_\delta)\), the full smooth far field and \(b(H)\), Taylor integration and the actual periodic quadrature give the explicit bound
\[
 \|\widetilde Q_n\|_{{\cal N}_j}\le
 q_j:=\sigma^4(C_QM_{j,4}+D_{j,2}/8)
                    +K_j(1+C_\zeta)\sigma^8.                   \tag{7}
\]
Here \(M_{j,4}\) bounds four periodic derivatives of the complete column integrand, \(D_{j,2}\) bounds its second derivative along \(\partial_\theta+\partial_\phi\), and \(K_j\) bounds the separated column. The factor \(1/8\) is the exact Taylor integral bound. The row perturbation norm is at most \(\sigma^8\); the feedback amplitude is at most \(C_\zeta\sigma^8\). The native four-derivative periodic argument supplies \(C_Q\). All are forward source constants. The \(O(\sigma^4)\) statement is about \(\widetilde Q_n\), **not** \(Q_n\).

To retain the signed passive correction, let \(F_0=H_0^\infty c_0\), \(A_0=k\|F_0\|^2>0\), and define the real linear functional
\[
 r[K]=\frac{-\Im(c_0^*b(K))
                    -2k\Re\langle F_0,K^\infty c_0\rangle}{A_0}.
\]
Put \(\Delta H=H_n-H_0\), \(v=\Delta H^\infty c_0\), and
\[
 d=k(2\Re\langle F_0,v\rangle+\|v\|^2),\qquad
 T_\rho=-\frac{k\|v\|^2+r[\Delta H]d}{A_0+d}.
\]
Direct division of the full quotient gives
\(\rho-1=r[\Delta H]+T_\rho\); its denominator is the positive native one. Consequently
\[
\begin{split}
 L_2&=Dc_0+r[D]E,\qquad L_3=D_1c_0+r[D_1]E,\\
 S_n:=W_0-U_n&=\sigma^2L_2-\frac{\sigma^3}{2}L_3+V_n,\\
 V_n&=-\widetilde Q_nc_0-r[\widetilde Q_n]E
                -T_\rho E-(\rho-1)\Delta Hc_0.                 \tag{8}
\end{split}
\]
Thus both the shifted source and its load/Gram-induced passive derivative enter the signed cubic-grid coefficient. In particular, differentiating just the Poisson column would be incomplete.

One independent remainder price is
\[
 v_j=(\sqrt2+C_r\|E\|_{C^{j+1}})q_j+
 |T_\rho|\|E\|_{C^{j+1}}+
                  |\rho-1|\|\Delta Hc_0\|_{C^{j+1}},            \tag{9}
\]
where \(C_r\) bounds the displayed linear functional \(r\) in \({\cal N}_j\). It bounds \(V_n\), and is \(O(\sigma^4)\) with fixed source constants. The exact formula for \(T_\rho\), or the native denominator lower bound, pays its last two terms. No unknown-current norm is used.

**A signed coefficient and a genuine cancellation.** On \(\Sigma_0\), \(W_0=0\), so the comparison current is exactly
\[
 J_{n,0}=\Im(S_n\bar q_0)-\Im(S_n\overline{\partial_{\nu_0}S_n}).
\]
Set
\[
 A_2=\Im(L_2\bar q_0),\qquad A_3=\Im(L_3\bar q_0).
\]
Equation (8), the product rule and fixed surface chart constants give
\[
 J_{n,0}=\sigma^2A_2-\frac{\sigma^3}{2}A_3+W_n,\qquad
 \|W_n\|_{H^{s-1}(\Sigma_0)}\le
 \epsilon_{n,s}:=C_s(\|q_0\|_{C^s}v_s+A_sA_{s+1}\sigma^4).
                                                                    \tag{10}
\]
Here \(\|S_n\|_{C^j(K_\delta)}\le A_j\sigma^2\) is the forward source estimate reconstructed from (6), the full quotient and separated kernels (priceR6 P23–P24). The quadratic term in (10) is retained; it is not signed away.

For a varying source meridian define, with the housing and \(E,q_0\) fixed,
\[
\begin{split}
 A(\vartheta;x)&=\Im\{[{\cal D}(\vartheta,\pi)c_0+
                                  r[{\cal D}(\vartheta,\pi)]E](x)
                                  \overline{q_0(x)}\},\\
 N(\vartheta)&=\int_{\Sigma_0}A(\vartheta;x)^2\,dS_0.
                                                                    \tag{11}
\end{split}
\]
This is an explicit source formula, with \(A_2=A(\bar\theta;\cdot)\). Varying \(\vartheta\) in this formula is mathematical differentiation of the fixed kernel; it does not select another physical source.

Rotational symmetry of \(B_0,C_\delta,p\) implies that \(q_0,E\) are axisymmetric and \(r[{\cal D}(\theta,\phi)]\) is independent of \(\phi\). The latter follows separately for its original-plane evaluation at \(-d\) and its full radiation pairing with the axisymmetric \(F_0\). Kernel covariance gives \(\partial_{\phi_y}P_{\delta,y}=-\partial_{\phi_x}P_{\delta,y}\). Therefore
\[
 A_3=\partial_\vartheta A(\bar\theta;\cdot)-\partial_{\phi_x}A_2,
 \quad
 \int_{\Sigma_0}A_2A_3\,dS_0=\frac12N'(\bar\theta).               \tag{12}
\]
The integral of \(A_2\partial_{\phi_x}A_2\) is zero by periodicity and the \(\phi\)-independent physical area density. This cancels only the azimuthal portion of the shifted deletion in this pairing. It assumes no symmetry of the drilled physical body or the new outer graph.

There is also an exact mean cancellation: \(\int A_2=\int A_3=0\). For any real source-column perturbation \(K\), the curve \(U_C+\rho(H_0+tK)(H_0+tK)c_0\) obeys the lossless optical identity, by its linked load and radiation Gram. Its total flux through \(\Sigma_0\) is zero. Differentiating at \(t=0\), where its trace is zero, gives
\(\int\Im((Kc_0+r[K]E)\bar q_0)=0\).
Apply this to every \({\cal D}(\theta,\phi)\), then differentiate the resulting identity in the source coordinates to cover \(D_1\). This argument uses only separated traces and smooth linear Green identities; it multiplies no singular source distributions.

The nonnegative \(N\) in (11) need not have a certified positive value from the supplied estimates. Native \(\ell=\|\operatorname{Obs}L_2\|_X>0\) does not imply \(\Im(L_2\bar q_0)\not\equiv0\). Neither the original \(f\)-angle nor nonconstant conormal phase proves that missing implication.

**Transport to the actual current wall.** Let \(j_a\) be the physical area Jacobian and \({\cal T}_au=j_a(u\circ Y_a)\). Define \(D_{a,s}=\|{\cal T}_a^{-1}\|_{H^{s-1}(\Sigma_0)\to Z_s}\) by the full native graph, inverse and area bounds. These are density, not scalar, transformations.

For the fixed comparison field \(U_n\), the complete moving-surface current identity is
\(\partial_t(J\,dS)=\operatorname{div}(vK+\tau J)dS\),
where \(K=\Im(z\nabla\bar z)\). Along the already executed \(Y_{ta}\), its trace is bounded by \(C_s(\sigma^2+a)\), its normal derivative by a forward constant, its normal velocity by \(C_sa\), and its tangential velocity by \(C_sta^2\). Hence
\[
 \|{\cal T}_aJ_n-J_{n,0}\|_{H^{s-1}(\Sigma_0)}
 \le\epsilon_{{\rm path},s}
 :=C_{{\rm path},s}a(\sigma^2+a)^2.                            \tag{13}
\]
This follows by integrating the divergence bound, including the tangential transport. It is valid for this already legal path; it does not assume that \(af\) fits a new high-order radius. \(C_{{\rm path},s}\) is obtained from its paid collar, fixed \(f\), finite inverse-map derivatives and the complete comparison source. Native \(a\le e_0/(4v_0)=O(\sigma^2)\) makes (13) \(O(\sigma^6)\), with its finite constant retained. A first-order graph term \(-af|q_0|^2\) is real; the density identity also pays the higher cancellations that a scalar trace estimate would miss.

**The exact physical cancellation on the current wall.** Write \(u_n=U_n|_\Sigma\), \(c_n^\Sigma=\partial_NU_n\), \(\tau_y=P_{\delta,y}|_\Sigma\). Exterior uniqueness gives \(\Lambda_B\tau_y=\partial_NP_{\delta,y}\); this is the current complete solver, not the old one. For any real smooth current-wall test \(\psi\), put
\[
 {\cal K}_\psi(y)=-i\int_\Sigma\psi
       [\bar u_n\Lambda_B\tau_y-\overline{c_n^\Sigma}\tau_y]\,dS,
 \qquad Q_\psi(V)=\int_\Sigma\psi\,\Im(\bar V\Lambda_BV)\,dS.
\]
Expansion of BOTH field/conormal slots gives the exact signed formula
\[
 \langle\psi,J_c\rangle
 =\langle\psi,J_n\rangle+ \Re I({\cal K}_\psi)+Q_\psi(V).         \tag{14}
\]
There is no independent error vector in the second slot.

Let \(F_n\) be the comparison scattered FF4 and
\(\ell_n(y)=-iF_y(d)-2\kappa\langle F_n,F_y\rangle_{L^2}\),
\(\kappa=k/(16\pi^2)\). The complete Green identity gives
\[
 {\cal K}_1=-\ell_n,\quad
 \Re I(\ell_n)=\kappa\|F_V\|_{L^2}^2,\quad
 Q_1(V)=\kappa\|F_V\|_{L^2}^2.                               \tag{15}
\]
The middle equality is the linked comparison/actual optical difference, derived using \(\rho\)'s exact numerator and denominator. Consequently the constant test in (14) cancels **exactly**, including its quadratic term.
The sign of the first equality can also be checked directly: the general complete-wall Green expression is
\[
 \int_\Sigma[V\overline{c_n^\Sigma}-\bar u_n\Lambda_BV]\,dS
       =F_V(d)-2i\kappa\langle F_n,F_V\rangle.
\]
Multiplying by \(i\) gives the kernel \({\cal K}_1=-\ell_n\).

For every real \(\alpha\),
\[
 \Re I({\cal K}_\psi)+Q_\psi
 =\Re I({\cal K}_\psi-\alpha\ell_n)+Q_{\psi+\alpha}.
                                                                    \tag{16}
\]
Thus for the current functional, optical subtraction is precisely centering the test by a constant. It does not turn all nonconstant physical source moments into quadratic errors. Let \(L_0^a,L_1^a\) be the forward bounds
\(\|V\|_\infty\le L_0^aE_+\),
\(\|\Lambda_BV\|_\infty\le L_1^aE_+\), obtained directly from the separated source kernels on the actual wall. A source-specific price is
\[
 P_\psi=\inf_{\alpha\in\mathbb R}
 \left\{{\cal E}({\cal K}_\psi-\alpha\ell_n)
       +L_0^aL_1^a\|\psi+\alpha\|_{L^1(\Sigma)}E_+^2\right\}.
                                                                    \tag{17}
\]
It bounds the absolute value of the physical difference in (14). The full signed moment remains (4),(14); (17) is only an upper price. It vanishes for constant \(\psi\), and is no worse than its \(\alpha=0\) bound. There is no proved relative smallness of its nonconstant part at the old \(h\).

**The resulting magnitude interval.** Take the explicit transported test
\(\psi=A_2\circ Y_a^{-1}\). Set
\[
 C_\sigma=\sigma^2N(\bar\theta)-\frac{\sigma^3}{4}N'(\bar\theta),
 \quad
 \varepsilon_\psi=
 \|A_2\|_{H^{1-s}(\Sigma_0)}
       (\epsilon_{n,s}+\epsilon_{{\rm path},s})+P_\psi.
\]
Equations (10)–(17), with the physical area factors included, prove
\[
 C_\sigma-\varepsilon_\psi
 \le\int_\Sigma\psi J_c\,dS
 \le C_\sigma+\varepsilon_\psi.                              \tag{18}
\]
If \(\psi\ne0\), this gives the entirely source-based lower estimate
\[
 L_s^{\rm src}:=
 \frac{(|C_\sigma|-\varepsilon_\psi)_+}{\|\psi\|_{Z_s'}}
 \le \|J_c\|_{Z_s}.                                          \tag{19}
\]
Set \(L_s^{\rm src}=0\) when \(A_2=0\); no division by an unproved nonzero quantity is made. Formula (18), not just its absolute-value consequence, retains the signed information.

One can also retain cancellation between the two displayed source coefficients before testing. Put \(G_\sigma=\sigma^2A_2-\sigma^3A_3/2\) and \(\psi_\sigma=G_\sigma\circ Y_a^{-1}\). The same proof gives
\[
 \left|\langle\psi_\sigma,J_c\rangle-
                      \int_{\Sigma_0}G_\sigma^2\,dS_0\right|
 \le \|G_\sigma\|_{H^{1-s}}
       (\epsilon_{n,s}+\epsilon_{{\rm path},s})+P_{\psi_\sigma}.
                                                                    \tag{19a}
\]
The positive part of this explicit integral minus its displayed price, divided by \(\|\psi_\sigma\|_{Z_s'}\), is a second lower bound when \(G_\sigma\ne0\); set it to zero otherwise. Either bound, or their maximum, may be used in (22). This test uses the fully specified leading source, not \(J_c\) as its own test, and covers the possible vanishing of \(A_2\). No strict positivity is inferred without paying the error.

For completeness an unconditional upper estimate is also available. Let \(\widehat V_j=L_j^aE_+\) bound the physical error and its ambient derivatives on the current wall. The complete product expansion in (14) gives
\[
 \epsilon_{{\rm phys},s}
 =C_s\left(\|c_n^\Sigma\|_{C^s}\widehat V_s+
       \|u_n\|_{C^s}\widehat V_{s+1}
                          +\widehat V_s\widehat V_{s+1}\right).
\]
The comparison traces and their derivatives are bounded by their displayed complete sources. Then
\[
\begin{split}
 \|J_c\|_{Z_s}\le U_s^{\rm src}:={}&D_{a,s}
 \left(\|G_\sigma\|_{H^{s-1}(\Sigma_0)}
       +\epsilon_{n,s}+\epsilon_{{\rm path},s}\right)
       +\epsilon_{{\rm phys},s}.                            \tag{20}
\end{split}
\]
Every item is a source, forward-kernel, quotient, or geometry quantity; none is defined as \(\|J_c\|/e\). The retained leading norm can, if needed, be bounded by \(\sigma^2\|A_2\|+\sigma^3\|A_3\|/2\), with a possible loss of cancellation. The signed price (17) can be sharper than the unsigned physical term in (20). Neither upper bound is automatically small.

**Finite comparison with the requested allowance.** At this same old state write
\[
 {\cal B}_s=H_sM_p(1+M_p)^2e^3,\qquad
 \|b\|_{C^{s+8}}\le M_pe,\qquad M_pe<r_{\rm geo}.               \tag{21}
\]
The last condition is separate. The actual reaches, channel cores, gap, complete inverses, extension cutoffs and any required class slack determine \(r_{\rm geo}\); an \(H^s\) bound does not pay it. The outer-only physical density law gives
\[
 \|{\cal T}_bJ_{c,b}\|_{Z_s}\ge L_s^{\rm src}-{\cal B}_s.
                                                                    \tag{22}
\]
Thus \(L_s^{\rm src}>{\cal B}_s+\tau\) excludes reaching the absolute tolerance \(\tau\) by this specified budgeted outer-only graph. For a requested relative reduction to \(\epsilon\|J_c\|\), a sufficient exclusion test is \((1-\epsilon)L_s^{\rm src}>{\cal B}_s\). These conclusions exclude neither an inner control nor a current solve using the full map, nor an actuator outside this budget.

There is a finite source-scale comparison, without any parameter limit:
\[
 H_sM_p(1+M_p)^2(c_-\ell)^3\sigma^6
 \le{\cal B}_s\le
 H_sM_p(1+M_p)^2(c_+\ell)^3\sigma^6.                          \tag{23}
\]
Equations (18)–(23) are directly comparable at the frozen values. The leading signed numerator is \(\sigma^2N-\sigma^3N'/4\), its grid/passive nonlinear remainder is priced at \(\sigma^4\), its executed-graph density change at \(\sigma^6\), and its physical source term retains the full linear price \(P_\psi\) as well as its quadratic part. The native \(E_+\) qualification is of order \(\sigma^2\); it does not dominate that new nonconstant moment by \(\sigma^6\), or even by a fixed fraction of \(\sigma^2N\). No new \(n,h,\delta,f,\theta_*\), seed, or source weights are chosen to force (22).

In particular, the current record gives no proved value of \(N,N'\) and \(P_\psi\) satisfying the lower test, and no upper bound (20) below \({\cal B}_s\). A large upper price is not a lower obstruction. Conversely, even \(U_s^{\rm src}\le{\cal B}_s\) would only compare magnitudes: an upper bound on possible outer change does not prove the desired current is reachable.

The physical observation debit stays quadratic. For the same real outer height,
\[
 L(0,b)=-O_B(qb)=O_B\dot z-O_B(b\Lambda_Bz),\qquad
 \|O_B(b\Lambda_Bz)\|_X\le M_se\|b\|_{H^s}.
\]
At (21) this costs at most \(M_sC_{\rm emb}M_pe^2\), in addition to the full-observation Taylor remainder \(Q_RM_p^2e^2\). The current cubic law does not remove either cost or replace the complete \(X\) by optical \(L^2(S^2)\).

The remaining concrete signed-source inequality is (18) against (21), with its **already frozen** coefficients. The new content is its signed shifted-grid/passive expansion, the exact azimuthal cancellation in the chosen physical test, and the exact interpretation of linked optical cancellation for that test. It supplies no claimed occupancy, renewal or exact CB endpoint.

Direct reading, source binding and action boundaries are recorded in [CURRENT_MAGNITUDE_READ_LEDGER.md](CURRENT_MAGNITUDE_READ_LEDGER.md).
