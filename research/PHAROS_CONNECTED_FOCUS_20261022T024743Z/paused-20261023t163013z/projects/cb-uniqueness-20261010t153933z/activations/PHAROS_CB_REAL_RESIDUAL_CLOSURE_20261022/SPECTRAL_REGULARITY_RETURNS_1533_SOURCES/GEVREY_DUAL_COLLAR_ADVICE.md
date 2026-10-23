ADVICE_ONLY — sub76, SAME native home — 2026-10-23 UTC. execution_backend: PHAROS.

**Result. The requested collar family can be constructed for the SAME source.** Keep the actual frozen first-H outer body \(B=B^+\), its current conormal \(q_B\), the previously fixed occupied chart and disk, and
\[
 a=iq_B\psi,\qquad
 \psi(\varkappa(z))=\exp[-(1-|z|^2/r^2)^{-1}]\quad (|z|<r),
\]
extended by zero. There are fixed positive constants \(\tau_0,c_{\rm jet},C_{\rm jet},C_{\rm out}\) and, for every \(0<\tau\le\tau_0\), a smooth test function \(\varphi_\tau\) on the closed physical exterior such that
\[
\begin{gathered}
 \varphi_\tau|_{\Gamma_B}=0,\qquad
 \partial_{\nu_{G_B}}\varphi_\tau|_{\Gamma_B}=a,\qquad
 \operatorname{supp}\varphi_\tau
 \subset\{y+t\nu_B(y):y\in\operatorname{supp}a,\ 0\le t\le2\tau\},\\
 \|L\varphi_\tau\|_{L^2(0<t<\tau)}
       \le C_{\rm jet}e^{-c_{\rm jet}/\tau},\qquad
 \|L\varphi_\tau\|_{L^2(\tau\le t\le2\tau)}
       \le C_{\rm out}\tau^{-1/2},\qquad L=\Delta+k^2.       \tag{1}
\end{gathered}
\]
Here \(\nu_{G_B}=-\nu_B\) at the material wall. If “conormal” instead means the material normal, the second identity is \(\partial_{\nu_B}\varphi_\tau=-a\); this is the same sign convention as the previous collar/Green identity. The source itself is not approximated, mollified, or replaced by a singular vector.

Let \(D=\log\alpha/\log q_{\rm cone}>0\) be the SAME admissible boundary-cone exponent in the previous ARRV argument. The new source-weighted tail estimate is
\[
 \boxed{\quad
 E_a(s)\le \min\left\{m,\,
 D_a[\log(1+c_B/s)]^{-\mu},\,
 C_{\rm Gv}\exp\{-c_{\rm Gv}[\log(1+c_B/s)]^{1/(D+1)}\}\right\}.
 \quad}                                                        \tag{2}
\]
It holds for \(0<s\le S_B\), with the exact old boundary and observation norms. The positive constants are specified by source, local coefficient, geometry, complete outgoing forward, and cone quantities below; there is no inverse-observation norm in them. In particular the resulting sufficient dual price has the improved form
\[
 p_a(\varepsilon)\le {m\over c_B}
 \left[\exp\!\left(\max\left\{1,\log(1+c_B/S_B),
 \left[c_{\rm Gv}^{-1}\log(C_{\rm Gv}/\varepsilon)\right]^{D+1}
 \right\}\right)-1\right].                                  \tag{3}
\]
This improves the previous certificate of exponential order in a negative power of \(\varepsilon\). It is a fixed-body dual upper bound with unevaluated actual constants. It is neither a physical real-control price nor a renewed-state estimate. All new arguments here are advice, not accepted facts.

**1. Exact inputs and the all-order cost.**

Use the original \(D_*,B^+\) from ac6edaca56e3ddfa, not a newly selected member. Write \(T=U_{D_*}|_{\Gamma_B}\), \(R=\operatorname{Obs}(U_B-U_{D_*})=-O_BT\), and \(e=\|R\|_X>0\). The previously fixed disk has \(\operatorname{Im}(T\overline{q_B})\ge j_0>0\), hence
\[
 m=\|a\|_{H'}>0,\qquad n_0=\int_{\Gamma_B}\psi\operatorname{Im}(T\overline{q_B})\,dS_B>0.
\]
Keep
\[
 H=H^{1/2}(\Gamma_B),\quad
 \|g\|_H^2=(g,(I-\Delta_{\Gamma_B})^{1/2}g)_{L^2(dS_B)},\quad H'=H^{-1/2}(\Gamma_B),
\]
and exactly
\[
 \|(w,F)\|_X^2=
 \sum_{|\alpha|\le2}\int_{50/k<|x|<52/k}|\partial^\alpha w|^2dx
 +\int_{S^2}(|F|^2+|\nabla_SF|^2+|\nabla_S^2F|^2)\,d\omega .       \tag{4}
\]
Every Cartesian multiindex occurs once; the entire complex FF4 is retained. Put \(O_Bg=\operatorname{Obs}E_B^+g\), \(K_B=O_B^*\), and
\[
 p_a(\varepsilon)=\inf_{\|K_B\lambda-a\|_{H'}\le\varepsilon}\|\lambda\|_{X^*}.
\]
These are mathematical complex trace tests and real duals represented through complex Hilbert pairings.

The old localization chart is explicitly \(\varkappa=\Psi_{\alpha_* f}Y_0\), with the finite real trigonometric polynomial \(f\) already fixed in ac6. At the wall its formula is \(Y_0+\alpha_*f\nu_0\); the ambient cutoff is identically one there. This chart and the actual normal are analytic. Local analytic Dirichlet regularity for the actual zero-wall solution gives analytic \(q_B\) on a slightly larger chart. The previous source report proved, for this very bump,
\[
 \|\partial_z^\gamma a\|_\infty
       \le A_a B_a^{|\gamma|}(|\gamma|!)^2.                       \tag{5}
\]
Its constants include the actual analytic \(q_B\) bounds, the fixed radius \(r\), and chart conversion; in particular \(B_a\) pays the bump scale \(r^{-1}\). This is Gevrey two, not analytic regularity of \(a\). The local analytic-wall input and its primary-reading limits are inherited from WEIGHTED_SPECTRAL_TAILS_ADVICE §§1–2 and its complete ledger. No analyticity of an arbitrary later smooth wall is asserted.

Let \(K=\operatorname{supp}a\) in this chart, and take a fixed larger chart with \(K\) compactly contained in it. In an actual exterior normal tube,
\[
 x=\varkappa(z)+t\nu_B(\varkappa(z)),\qquad
 dx=J_\Gamma(z)J_t(z)\,dz\,dt,
\]
the operator has the exact form
\[
 L=\partial_t^2+H(z,t)\partial_t+\mathcal A(z,t,D_z),\qquad
 \mathcal A=\Delta_{\Gamma_t}+k^2
             =\sum_{|\beta|\le2}d_\beta(z,t)\partial_z^\beta .     \tag{6}
\]
Here \(H=\partial_t\log J_t\), and the parallel metric is pulled back by this tube. There is no reference-area, flat-metric, or reference-normal substitution. All coefficients are analytic on a fixed neighborhood of \(K\times\{0\}\). Choose actual constants \(C_0,C_1\ge1\) and a fixed tube width such that, for each coefficient \(c=H,d_\beta\),
\[
 \|\partial_z^\gamma\partial_t^l c\|_\infty
       \le C_0 C_1^{|\gamma|+l}(|\gamma|+l)!.                    \tag{7}
\]
They are determined by the actual analytic metric, its nondegeneracy and analytic neighborhood, and \(k\). Physical Jacobian bounds are kept separately in the volume constants.

**2. The formal Cauchy jets have a quantitative Gevrey majorant.**

Define smooth surface functions \(v_j\), all supported in \(K\), by
\[
 v_0=0,\quad v_1=-a,\qquad
 v_{j+2}=-\sum_{l=0}^j\binom jl\left[
 H_l v_{j-l+1}+\sum_{|\beta|\le2}d_{\beta,l}\partial_z^\beta v_{j-l}
 \right],\quad j\ge0,                                      \tag{8}
\]
where coefficient subscripts \(l\) mean the actual \(l\)-th normal derivative at \(t=0\). This is just the normal derivative of (6), solved for its next highest normal jet. It uses no elliptic Cauchy inverse.

One explicit finite choice of majorant parameters is
\[
 \begin{gathered}
 R_z\ge\max\{B_a,2C_1,1\},\qquad S_t\ge\max\{2C_1,1\},\\
 4C_0\left[S_t^{-1}+S_t^{-2}(1+2R_z+3R_z^2)\right]\le1.
 \end{gathered}                                                \tag{9}
\]
Then induction in (8) gives, for \(j\ge1\),
\[
 \boxed{\quad
 \|\partial_z^\gamma v_j\|_\infty
 \le A_a R_z^{|\gamma|}S_t^{j-1}[(|\gamma|+j-1)!]^2 .
 \quad}                                                        \tag{10}
\]
Here are the combinatorial details of the induction. For a Leibniz term with \(p\) derivatives on a coefficient and \(l\) normal derivatives on it, put \(d=p+l\), \(n=|\gamma|+j+1\). The coefficient contributes \(d!\); the jet factorial is at most \((n-d)!^2\). Summing tangential splits uses \(\sum_{|\eta|=p}\binom\gamma\eta=\binom{|\gamma|}p\), and then Vandermonde bounds the grouped binomial by \(\binom{|\gamma|+j}d\le\binom nd\). Consequently the normalized factorial factor is at most
\[
 \binom nd d!{[(n-d)!]^2\over(n!)^2}={(n-d)!\over n!}\le1.
\]
The remaining coefficient-to-jet scale ratios are at most \(2^{-d}\). Their sum is at most two. The first-order normal term therefore costs at most \(2C_0/S_t\), and the six tangential multiindices together at most \(2C_0(1+2R_z+3R_z^2)/S_t^2\). Equation (9) absorbs both. The \(v_0\) terms vanish, and (5) starts the induction. This also displays why the majorant remains Gevrey two, rather than acquiring an extra factorial at each recurrence.

Every \(v_j\) is a differential expression in the SAME \(a\); its order in \(a\) is at most \(j-1\). Since \(a\) and every derivative are flat at the support edge, all these jets extend by zero smoothly across that edge. Neither a tangential cutoff error nor a wider support is introduced.

**3. Finite truncation, exact boundary data, and both forcing costs.**

Fix \(\eta_*=1/128\). Shrink a positive \(\tau_0\), once, so that the physical tube through \(2\tau_0\) is embedded, lies inside \(|x|<45/k\), remains in the analytic coefficient neighborhood, and \(\tau_0\le\eta_*/(8S_t)\). Further geometric restrictions needed in §4 are imposed at this same choice. For \(0<\tau\le\tau_0\), set
\[
 N=N(\tau)=\left\lfloor{\eta_*\over S_t\tau}\right\rfloor\ge8,
 \qquad V_N(z,t)=\sum_{j=1}^N {v_j(z)t^j\over j!}.               \tag{11}
\]
This is a finite polynomial in \(t\). There is no assertion that the infinite Cauchy series converges.

For \(|\gamma|\le2\), \(l\le2\), consecutive absolute majorants of \(\partial_z^\gamma\partial_t^l V_N\) have ratio
\[
 S_t t\,{(|\gamma|+j)^2\over j+1-l}\le18\eta_*<1/2
\]
whenever the differentiated terms occur and \(0\le t\le2\tau\). Thus their finite sums are controlled by their first terms, with constants independent of \(N,\tau\). In particular, with actual source/coefficient constants,
\[
 |V_N|+|D_zV_N|+|D_z^2V_N|\le C t,
 \qquad |\partial_tV_N|+|\partial_t^2V_N|\le C.                 \tag{12}
\]
The constants include \(A_a,R_z,S_t\); no uncharged order-\(N\) seminorm remains outside (10).

The normal derivatives of \(LV_N\) at the wall vanish through order \(N-2\), by (8). A bound on the remaining Taylor tail can be checked directly. Write a coefficient \(c(z,t)=\sum_{l\ge0}c_l(z)t^l\) and let \(\mathcal R_Lc=\sum_{l\ge L}c_l(z)t^l\). Equation (7) gives \(|c_l|\le C_0C_1^l\), so \(|\mathcal R_Lc|\le C_0(C_1t)^L/(1-C_1t)\). The cancellations leave the exact identity
\[
 LV_N=\sum_{j=1}^N {v_jt^{j-1}\over(j-1)!}\mathcal R_{N-j}H
 +\sum_{|\beta|\le2}\sum_{j=1}^N
       {(\partial_z^\beta v_j)t^j\over j!}
                   \mathcal R_{\max(0,N-1-j)}d_\beta .
\]
Indeed the polynomial \(\partial_t^2V_N\) has no term of degree \(N-1\) or higher, and all lower total degrees cancel by (8). Substitution of (10) gives
\[
 \|LV_N\|_{L^\infty(K\times[0,2\tau])}
 \le C N^4(2\eta_*)^{N-1}
 \le C' e^{-c_{\rm jet}/\tau}.                                \tag{13}
\]
For example one may take \(c_{\rm jet}=\eta_*\log(1/(2\eta_*))/(8S_t)\), enlarging \(C'\). To see the factorial estimate, the normal first-order terms are bounded by a multiple of \(N(S_t t)^{N-1}(N-1)!\); the tangential second-order terms add at most a fixed factor times \(N^4\). Since \(S_t t(N-1)\le2\eta_*\), these have the displayed exponential decay. Polynomial factors in \(N\) are absorbed by half its exponential. This argument also pays the \(N+1\) tangential source derivatives that occur when \(L\) is applied.

Choose a fixed real \(\chi\in C^\infty([0,\infty))\), equal to one on \([0,1]\) and zero on \([2,\infty)\), and define
\[
 \varphi_\tau(z,t)=\chi(t/\tau)V_{N(\tau)}(z,t)                 \tag{14}
\]
in the exterior tube, extended by zero in the rest of \(G_B\). Flatness at the chart edge and the cutoff edge makes this a smooth function up to the physical wall. At that wall \(V_N=0\), \(\partial_tV_N=-a\), exactly, for every \(N\ge1\). Thus the trace and conormal in (1) are exact on the entire wall.

The complete forcing is
\[
 L\varphi_\tau=\chi LV_N
 +{2\chi'(t/\tau)\over\tau}\partial_tV_N
 +\left[{\chi''(t/\tau)\over\tau^2}
       +{H\chi'(t/\tau)\over\tau}\right]V_N .                  \tag{15}
\]
For \(t<\tau\), this is \(LV_N\). On the outer layer, (12) bounds the commutator by \(C/\tau\), and that layer has physical volume at most \(C_{\rm vol}\tau\). Equations (13)–(15), with the actual \(J_\Gamma J_t\), prove (1), after a harmless enlargement of constants. The polynomial outer cost is therefore explicitly \(\tau^{-1/2}\) in \(L^2\), not an unspecified \(\tau^{-N(\tau)}\) cost. The cutoff need not be analytic or Gevrey; only its first two fixed derivatives enter this norm.

This construction does not solve the homogeneous elliptic Cauchy problem in any fixed positive collar. Its thin inner forcing is small but not declared zero, its support shrinks with \(\tau\), and its total forcing has the paid outer-layer cost. It therefore makes no analyticity assumption about the nonzero compactly supported Cauchy datum.

**4. Complete outgoing forward estimate and the cone bound.**

Keep the previously used domain and actually measured ball:
\[
 \Omega=B_{53/k}\setminus\overline B,\qquad
 x_o=(51/k)e_1,\quad r_o=1/(4k).
\]
Use the same normalized forward constants
\[
 \|E_B^+g\|_{H^1_{\rho_0}(\Omega)}\le P_B\|g\|_H,\quad
 Q_B=\rho_0^{-3/2},\quad c_B=P_B/Q_B,\quad \|O_B\|\le S_B.       \tag{16}
\]
As before, \(P_B=C_{\rm lift}(1+K_{\rm inv}M_{\rm form})\) is an admissible choice from the full trace lift and the complete zero-inner-trace outgoing variational inverse at \(53/k\). It retains all physical and bounded-shell effects. The complete kernel majorant is
\[
 S_B^2=\int_{\Gamma_B}\|\mathcal P_B(y)\|_X^2dS_B(y),\quad
 \mathcal P_B(y)=
 \big(\partial_{\nu_y}G_B(\cdot,y)|_{50/k<|x|<52/k},
                   \partial_{\nu_y}U_B(y;-\cdot)\big).           \tag{17}
\]
Its \(X\) norm includes every derivative in (4). The second entry expresses the full Poisson far-field kernel, not extra physical measurements. Constants in (16)–(17) are fixed forward quantities, not norms of \(O_B^{-1}\) or \(K_B^{-1}\).

For \(h_g=\|g\|_H\), \(\delta_g=\|O_Bg\|_X>0\), let
\[
 E=P_Bh_g+Q_B\delta_g,\quad \eta=Q_B\delta_g,\quad
 \Lambda=\log(E/\eta)=\log(1+c_Bh_g/\delta_g).
\]
The particular input from [ARRV, version 1, proof of Theorem 5.3, equations (5.29)–(5.38)](https://arxiv.org/pdf/0907.2882v1) is the **pre-optimization interior-layer estimate**. After ordinary/normalized volume conversion and application to real and imaginary parts, it says
\[
 \|E_B^+g\|_{L^2(\Omega_r)}
 \le C_{\rm cone} E(r/t_c)^{-3/2}
            \exp[-\gamma(r/t_c)^D\Lambda],\quad 0<r<h_1,       \tag{18}
\]
where \(\Omega_r=\{\operatorname{dist}(x,\partial\Omega)>r\}\). Here \(t_c,h_1>0\), \(\gamma>0\), \(C_{\rm cone}\), and \(D=\log\alpha/\log q_{\rm cone}>0\) depend on the same actual Lipschitz geometry, observation-ball scales, coefficient bounds and entrance chain. The positive Helmholtz zeroth-order term is allowed. This uses neither material-side propagation nor a bounded-domain nonresonant Runge inverse. Unlike the final global logarithmic modulus, (18) retains the distance-to-wall parameter needed here.

Choose the earlier \(\tau_0\) also so that \(\tau_0/2<h_1\) and the outer layer of (14) lies in \(\Omega_{\tau/2}\). The latter follows from the actual normal reach and its fixed clearance from \(S_{53/k}\). Green's identity remains exact:
\[
 \langle g,a\rangle_{\Gamma_B}
       =\int_{G_B}(E_B^+g)\overline{L\varphi_\tau}\,dx.         \tag{19}
\]
For smooth \(g\) this is integration by parts; density and the complete \(H^{1/2}\to H^1\) forward bound give it for every \(g\in H\).

Split (19) at \(t=\tau\). Use the global forward \(L^2\) bound for the exponentially small part and (18), with \(r=\tau/2\), for the outer forcing. Put \(x=\tau/\tau_0\). Since \(\delta_g\le S_Bh_g\), the result is
\[
 { |\langle g,a\rangle|\over h_g}
 \le C_A e^{-A_0/x}
       + C_O x^{-2}\exp[-b_0x^D\Lambda],\qquad 0<x\le1,       \tag{20}
\]
where \(A_0=c_{\rm jet}/\tau_0\), \(b_0=\gamma(\tau_0/(2t_c))^D\). One may take
\[
 \begin{split}
 C_A&=\rho_0^{3/2}P_B C_{\rm jet},\\
 C_O&=C_{\rm out}C_{\rm cone}(P_B+Q_BS_B)
           \tau_0^{-1/2}(\tau_0/(2t_c))^{-3/2},
 \end{split}
\]
with any real/complex conversion factor included in \(C_{\rm cone}\). In dimension three the power \(x^{-2}\) is exactly the paid \(\tau^{-1/2}\) forcing times the \(\tau^{-3/2}\) cone-cover factor. No cost is dropped by restricting the source to its actual smaller support.

Set \(\beta=1/(D+1)\). For \(\Lambda\ge1\), choose \(x=\Lambda^{-\beta}\) in (20). Then
\[
 { |\langle g,a\rangle|\over h_g}
 \le(C_A+C_O)(1+\Lambda^{2\beta})
                   e^{-\kappa_0\Lambda^\beta},\qquad
 \kappa_0=\min(A_0,b_0)>0.                                    \tag{21}
\]
For example, choose
\[
 c_{\rm Gv}=\kappa_0/2,\qquad
 C_{\rm Gv}=\max\left\{m e^{c_{\rm Gv}},
          (C_A+C_O)(1+16/\kappa_0^2)\right\}.                  \tag{22}
\]
The polynomial in (21) is then absorbed. The elementary bound \(|\langle g,a\rangle|\le m h_g\) covers \(0<\Lambda<1\). Thus for every trace \(g\),
\[
 |\langle g,a\rangle|
 \le C_{\rm Gv}\|g\|_H
       e^{-c_{\rm Gv}[\log(1+c_B\|g\|_H/\|O_Bg\|_X)]^\beta}. \tag{23}
\]
Zero observation implies \(g=0\) by the already retained full-exterior uniqueness. This proves the source-functional estimate, without guessing a source coefficient in the observation singular basis.

**5. Actual weighted tails and the upper-price certificate.**

Use the exact singular system \(O_Bu_j=\sigma_jv_j\) of these norms and write \(J_H^{-1}a=\sum b_ju_j\). Set
\[
 E_a(s)^2=\sum_{\sigma_j\le s}|b_j|^2,\qquad
 W_a(s)^2=\sum_{\sigma_j>s}{|b_j|^2\over\sigma_j^2}.
\]
On the spectral subspace \(\sigma_j\le s\), one has \(\|O_Bg\|_X\le s\|g\|_H\). Taking the supremum of (23) over its unit ball proves the Gevrey term in (2). The other two terms are the elementary norm bound and the prior explicit collar/log bound; both remain valid for the same source.

Let \(\Phi_{\rm Gv}(s)\) denote the right-hand side of (2). The improved weighted partial-sum certificate is
\[
 \boxed{\quad W_a(s)^2\le\overline W_{\rm Gv}(s)^2
 ={m^2\over S_B^2}+2\int_s^{S_B}{\Phi_{\rm Gv}(t)^2\over t^3}\,dt
 \le {m^2\over s^2}.\quad}                                    \tag{24}
\]
Indeed Stieltjes integration gives the exact identity
\[
 W_a(s)^2={m^2\over S_B^2}-{E_a(s)^2\over s^2}
                  +2\int_s^{S_B}{E_a(t)^2\over t^3}\,dt.
\]
The convention includes threshold atoms in \(E_a\) and excludes them from \(W_a\), so multiplicities cause no missing term. Equation (24) drops only the displayed nonpositive term. It is never worse than the earlier integral certificate because the earlier modulus is retained in the minimum.

For \(0<\varepsilon<m\), put
\[
 \Lambda_\varepsilon=\max\left\{1,\log(1+c_B/S_B),
      [c_{\rm Gv}^{-1}\log(C_{\rm Gv}/\varepsilon)]^{D+1}\right\},
 \qquad s_\varepsilon={c_B\over e^{\Lambda_\varepsilon}-1}.       \tag{25}
\]
Then \(E_a(s_\varepsilon)\le\varepsilon\). The genuine finite spectral cutoff dual with Riesz vector \(\sum_{\sigma_j>s_\varepsilon}(b_j/\sigma_j)v_j\) has error at most \(\varepsilon\), and
\[
 p_a(\varepsilon)\le\overline W_{\rm Gv}(s_\varepsilon)
                  \le {m\over c_B}(e^{\Lambda_\varepsilon}-1). \tag{26}
\]
This is (3). The bound is explicit in the previously identified actual constants; it does not claim numerical singular vectors or evaluated numerical prices. For each tolerance one can also take the smaller of this certificate and the previous log-tail certificate, since each constructs a legitimate lift of the same \(a\).

**6. The physical consumer and all transpose terms remain separate.**

Let \(\mathcal U_\varepsilon\) be the upper bound in (26), or its smaller weighted-integral version, and choose the cutoff lift. Its norm \(M_\varepsilon\le\mathcal U_\varepsilon\) and its error is at most \(\varepsilon\). For \(\varepsilon\le n_0/(2\|T\|_H)\),
\[
 { |\lambda_\varepsilon(R)|\over M_\varepsilon}
       \ge {n_0\over2\mathcal U_\varepsilon}.
\]
A sufficient joint physical relative-tolerance schedule is therefore
\[
 0<\eta_\varepsilon\le\min\{1/2,n_0/(4e\mathcal U_\varepsilon)\},
 \qquad
 { |\lambda_\varepsilon(R)|\over M_\varepsilon}
                   -\eta_\varepsilon e
       \ge {n_0\over4\mathcal U_\varepsilon}>0.                 \tag{27}
\]
The new schedule has exponential order in minus a power of \(\log(1/\varepsilon)\), instead of minus a power of \(1/\varepsilon\). It still shrinks to zero. The old lower bound and fixed-relative-tolerance failure are not contradicted or withdrawn.

If \(r_\varepsilon=K_B\lambda_\varepsilon-a\), the complete forced transposes are still
\[
 \begin{split}
 a_D^\varepsilon&=T_{DB}^*a+T_{DB}^*r_\varepsilon,\\
 L_B^*\lambda_\varepsilon&=-\operatorname{Re}(q_B\overline{r_\varepsilon}),\\
 L_D^*\lambda_\varepsilon&=\operatorname{Re}(q_D\overline{T_{DB}^*a})+O(\varepsilon),\\
 \text{each paid trace column}&:
       A_D^*T_{DB}^*a-A_B^*a+O(\varepsilon).
 \end{split}                                                   \tag{28}
\]
All normalized components are divided by the SAME \(M_\varepsilon\). The errors include the actual trace/multiplier norms, normals, areas and physical wall separation. No vanishing of the inner leading term has been proved. Nothing in (1) or (26) constructs a real wall velocity, estimates the complete real-control inverse, or realizes a finite physical phase carrier. The test function's Cauchy-jet truncation is not a physical incident field or a physical control truncation.

**7. Cost and binding summary.**

| Input or cost | Exact scope |
|---|---|
| \(a,r,K,A_a,B_a\) | Original fixed localized density \(iq_B\psi\), actual current conormal and physical chart. All-order Gevrey-two bound pays derivatives through \(N(\tau)+1\); the density and support never vary. |
| \(C_0,C_1,R_z,S_t,J_\Gamma,J_t\) | Actual analytic normal-coordinate coefficients, area and volume. Explicit recurrence (8), majorant (9)–(10), and residual tail (13) pay their derivative use. |
| \(\tau_0,C_{\rm jet},c_{\rm jet},C_{\rm out}\) | Fixed analytic collar, normal reach, observer clearance and cutoff derivatives. Exact zero Dirichlet/conormal, exponentially small inner forcing, \(\tau^{-1/2}\) outer forcing. |
| \(P_B,Q_B,S_B\) | Complete outgoing forward inverse, trace lift, exact \(H^{1/2}\) and master \(X\) norms, full Poisson/FF4 kernel and every observation derivative. No inverse observation price. |
| \(C_{\rm cone},t_c,h_1,\gamma,D\) | SAME full physical exterior and measured ball. ARRV's actual entrance chain, cone contraction and three-sphere exponent; fixed geometric/coefficient dependence. |
| \(C_{\rm Gv},c_{\rm Gv}\) | Given by (20)–(22); source-functional estimate first, actual weighted tails second. No singular-vector alignment premise. |
| \(T_{DB}^*,L_D^*,L_B^*,A_D,A_B\) | Complete forced inner and ordinary/paid physical transposes survive; no omitted wall or assumed affordable real correction. |

The affirmative result is the finite-jet family and the improved fixed-source dual modulus. It does not give an evaluated useful physical amplitude, a uniformly analytic renewed body, or an invariant iteration. Sub69's physical carrier/Gevrey first-jet work and sub85's expanding-ball Runge work are neither consumed nor duplicated.

The [complete direct read/source/binding ledger](GEVREY_DUAL_COLLAR_READ_LEDGER.md) distinguishes new source reads, inherited scopes, truncation recovery, and an unread later COMMON snapshot. Originals are preserved. No Goal tool, actor, gate/fact submission, credential/private-memory access, mathematical computation, native-store mutation, publication, external message, or automatic successor was used.
