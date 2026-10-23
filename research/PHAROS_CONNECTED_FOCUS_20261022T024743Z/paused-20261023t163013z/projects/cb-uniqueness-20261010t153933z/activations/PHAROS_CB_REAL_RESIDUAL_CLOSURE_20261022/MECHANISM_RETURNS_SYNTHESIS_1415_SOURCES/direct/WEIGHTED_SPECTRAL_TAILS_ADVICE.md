ADVICE_ONLY — sub76, same native home — 2026-10-23 UTC. execution_backend: PHAROS.

**Result.** There is a source-specific upper certificate for the requested price on the actual frozen first-H output. It does not require an estimate of individual singular coefficients or an additional assumption on their alignment. With the actual constants defined below,
\[
 E_a(s)\le \min\left\{m,\frac{D_a}{[\log(1+c_B/s)]^\mu}\right\},\qquad 0<s\le S_B,\quad 0<\mu<1.                 \tag{1}
\]
Here \(m=\|a\|_{H'}\), \(D_a\) is an explicitly defined collar-source norm times fixed forward/propagation constants, and \(S_B\) is a complete-kernel upper bound for the exact observation operator. Consequently, for every \(0<\varepsilon<m\),
\[
\begin{split}
 L_\varepsilon&=\max\left\{1,\log(1+c_B/S_B),(D_a/\varepsilon)^{1/\mu}\right\},\\
 s_\varepsilon&=\frac{c_B}{\exp L_\varepsilon-1},\\
 p_a(\varepsilon)&\le \overline W_a(s_\varepsilon)
                 \le \frac{m}{c_B}(\exp L_\varepsilon-1).
\end{split}                                                        \tag{2}
\]
The computable-in-principle scalar bound \(\overline W_a\) is given in (15); no numerical computation was performed. These are fixed-body estimates, with finite specified constants, not numerically evaluated, sharp, or uniform renewal prices. The source regularity already available is enough. In particular, the originally chosen bump is Gevrey two, and the actual frozen outer wall is analytic; neither needs to be changed. The upper certificate itself needs only two derivatives of \(a\).

The new mechanism is **global propagation from the measured annulus, followed by a source-dependent Green test in a physical collar**. It is different from the preceding lower bound, which propagated a nearly zero adjoint Cauchy pair from an unused wall patch. Both bounds can hold. All new deductions in this note remain advice, not newly accepted facts.

**1. The body, density and norms are exactly the previously selected ones.**

Keep the actual pair \(D=D_*\), \(B=B^+=B_{\alpha_*f}\) in accepted ac6edaca56e3ddfa, its finite design and positive \(h_*\), and
\[
 R=\operatorname{Obs}(U_B-U_D),\quad e=\|R\|_X>0,\quad T=U_D|_{\Gamma_B}.
\]
The symbol \(\alpha_*\) here denotes the already executed real step, to distinguish it from the density \(a\). No parameter or physical body is selected again. On the same chart \(\varkappa\) and disk \(|z|<r\) chosen in DUAL_LOCALIZATION_PRICE_ADVICE, retain
\[
 J=\Im(T\overline{q_B})\ge j_0>0,\qquad
 \psi(\varkappa(z))=\exp[-(1-|z|^2/r^2)^{-1}]
\]
inside the disk and zero outside. Thus
\[
 a=iq_B\psi,\quad m=\|a\|_{H'}>0,\quad
 n_0=\int_{\Gamma_B}J\psi\,dS_B>0.                                \tag{3}
\]
This is the same actual density, not a replacement chosen to match a singular vector. The disjoint patch used in the old lower bound can remain unchanged.

The observation space has the precise norm
\[
 \|(w,F)\|_X^2=
 \sum_{|\alpha|\le2}\int_{50/k<|x|<52/k}|\partial^\alpha w|^2dx
 +\int_{S^2}(|F|^2+|\nabla_SF|^2+|\nabla_S^2F|^2)d\omega .          \tag{4}
\]
Every Cartesian multiindex occurs once. The full complex FF4 component remains. On the actual surface use
\[
 H=H^{1/2}(\Gamma_B),\qquad
 \|g\|_H^2=(g,(I-\Delta_{\Gamma_B})^{1/2}g)_{L^2(dS_B)},
 \qquad H'=H^{-1/2}(\Gamma_B)
\]
with its exact dual norm. Pairings below are \(\langle g,a\rangle=\int g\bar a\,dS_B\). As before, real duals of the complex observation space are represented by real parts of complex Hilbert pairings. Put
\[
 O_Bg=\operatorname{Obs}E_B^+g,\qquad K_B=O_B^*,\qquad
 p_a(\varepsilon)=\inf_{\|K_B\lambda-a\|_{H'}\le\varepsilon}\|\lambda\|_{X^*}.
\]
The known compactness/injectivity, attained minimum and exact-duality formula are reused at their prior advice scope. The direct estimate below also proves a finite upper certificate by separation. It does not substitute a physical control space for \(H\).

**2. Actual regularity: a Gevrey bump is already compatible with the occupied patch.**

The envelope in ac6 permits arbitrary smooth future heights, but the literal output being used is more special. Its boundary parameterization is
\[
 \varkappa_+(\theta,\phi)=Y_0(\theta,\phi)+\alpha_*f(\theta,\phi)\nu_0(\theta,\phi),
                                                                    \tag{5}
\]
where \(Y_0,\nu_0\) are the analytic torus maps and \(f\) is the once-selected finite trigonometric polynomial. The accepted embedding/reach conditions apply. Therefore this particular wall has analytic local charts and metric. The smooth ambient cutoff in ac6 is identically one near the wall; it does not remove the analyticity of (5). This inference does not assert analyticity of every member of the smooth eligibility class.

On an analytic wall patch the actual homogeneous Dirichlet solution has analytic boundary regularity. The same statement applies, in the source variable, to the complete Green kernel (including its outgoing correction) and its Poisson conormal, since their poles are separated from this patch. For this local regularity statement one may use Venkatesha Murthy's boundary theorem with \(M_n=n!\): the flattened Helmholtz operator has analytic elliptic coefficients, Dirichlet data are zero, and the local Dirichlet estimate supplies admissibility. The theorem is local; it imposes no nonresonance condition on a bounded physical shell. [Murthy, 1961, pp. 356, 359–360](https://www.numdam.org/item/ASNSP_1961_3_15_4_355_0.pdf).

Consequently there are fixed \(Q_q,B_q>0\), depending on this body, a slightly larger analytic chart, its collar, and the full forward solution norm, such that
\[
 \sup_{|\alpha|=j}\|\partial_z^\alpha(q_B\circ\varkappa)\|_\infty
       \le Q_q B_q^j j!,\qquad j\ge0.                              \tag{6}
\]
This uses the **new** \(q_B\), not \(q_0\). No continuation to the housing, channels or cavity is claimed. These analytic constants have not been numerically evaluated and are not needed for (1)–(2).

For \(\sigma>1\), \(\exp[-(1-|z|^2/r^2)^{-1/(\sigma-1)}]\), extended by zero, is a supported Gevrey-\(\sigma\) function. To see the order directly, Cauchy's estimate for \(\exp(-t^{-\beta})\) on a disk of radius \(c_\beta t\) gives \(j!C_\beta^j t^{-j}e^{-c_\beta' t^{-\beta}}\); maximizing in \(t>0\) bounds this by \(C_\beta^{j+1}(j!)^{1+1/\beta}\). Composition with the quadratic disk defining function and rescaling pay a factor \((C_\sigma/r)^j\). The original choice has \(\beta=1\), hence \(\sigma=2\). Combining it with (6) gives, on the same physical patch,
\[
 \|\partial_z^\alpha(a\circ\varkappa)\|_\infty
       \le A_a B_a^{|\alpha|}(|\alpha|!)^2,\quad
 B_a\le C\max\{B_q,C_2/r,1\}.                                    \tag{7}
\]
The analytic area factor can be included with its own analytic constants. The point is existence and the displayed scale dependence, not a numerically optimal value of \(C\). The source is nonzero and vanishes on an open complement, so it is not analytic. There is no assumption of analytic compact support. Other \(\sigma>1\) choices could remain inside the same \(J>0\) disk without changing the body, but (1)–(2) use the original \(\sigma=2\) source.

Likewise the complete separated vector kernel
\[
 \mathcal P_B(y)=\left(\partial_{\nu_y}G_B(\cdot,y)|_A,
                 \partial_{\nu_y}U_B(y;-\cdot)\right)\in X
\]
is smooth, and analytic in analytic source charts with factorial bounds depending on the actual inverse, source/observer clearances and local coefficient bounds. Its second component is the complete FF4 Poisson kernel; auxiliary incident directions only express that kernel. The estimate below retains the whole vector, including all the Cartesian derivatives and the sphere covariant derivatives in (4). It does not infer a bound on \(b_j\) from analyticity of this kernel alone.

**3. A source-specific collar quantity with a finite, explicit cost.**

Fix an exterior normal collar of thickness \(\ell>0\) smaller than the actual outer reach, inside \(|x|<45/k\). Its coordinates are
\[
 x=y+t\nu_B(y),\quad 0\le t<\ell,\quad
 dx=J_t(y)\,dS_B(y)\,dt,\quad H_t=\partial_t\log J_t.
\]
Here \(J_0=1\); \(J_t\), the parallel-surface metric and all their derivatives are actual physical quantities. Choose a fixed real \(\chi\in C^\infty([0,\infty))\), equal to one near zero and zero near and beyond one, and write \(\chi_\ell(t)=\chi(t/\ell)\). Define
\[
 \varphi_a(y+t\nu_B(y))=-t\chi_\ell(t)a(y),
 \qquad \varphi_a=0\text{ off the collar}.                          \tag{8}
\]
This is a mathematical test function. It changes no field, boundary or physical source. It has zero value on every boundary component of a truncated exterior and outward-fluid normal derivative \(a\) on \(\Gamma_B\), since the outward normal of that exterior there is \(-\nu_B\).

Let \(L=\Delta+k^2\) and set
\[
 F_a=\|L\varphi_a\|_{L^2(G_B)}.
\]
The forcing \(L\varphi_a\) is supported on this finite collar, and its norm has the following actual-quantity formula:
\[
\begin{split}
 F_a^2=\int_0^\ell\!\int_{\Gamma_B}J_t\big|&
 [2\chi_\ell'+t\chi_\ell''+H_t(\chi_\ell+t\chi_\ell')+k^2t\chi_\ell]a\\
 &+t\chi_\ell\Delta_{\Gamma_t}a\big|^2\,dS_B\,dt .
\end{split}                                                        \tag{9}
\]
In this formula \(a\) on \(\Gamma_t\) means its constant-normal transport; \(\Delta_{\Gamma_t}\) is pulled back with the actual parallel metric. There is no flat-area or reference-normal substitution. In particular,
\[
 F_a\le C_{\rm tub,\chi}\left[
  (\ell^{-1/2}+H_*\ell^{1/2}+k^2\ell^{3/2})\|a\|_{L^2}
       +\ell^{3/2}\|a\|_{H^2(\Gamma_B)}\right],                    \tag{10}
\]
where \(H_*=\sup|H_t|\) and \(C_{\rm tub,\chi}\) includes the actual metric/Jacobian bounds and the finite cutoff derivatives. The \(H^2\) source cost is finite already from native smooth regularity. In local coordinates it is bounded by the product rule using \(q_B\)'s derivatives through order two and
\(\|D^j\psi_r\|_{L^2(dz)}\le C_{\psi,j}r^{1-j}\), \(0\le j\le2\), with the physical chart conversion constants. Thus shrinking the patch or collar has a visible cost. For the fixed \(r,\ell\) no all-order estimate is required. Also \(F_a>0\): otherwise (8) would be a homogeneous Helmholtz field with bounded support in connected \(G_B\), hence zero, contradicting its nonzero boundary conormal.

For every \(g\in H\), \(u_g=E_B^+g\) satisfies the exact Green identity
\[
 \langle g,a\rangle_{\Gamma_B}
       =\int_{G_B}u_g\,\overline{L\varphi_a}\,dx .                 \tag{11}
\]
The boundary value of \(\varphi_a\) is zero, its other boundary terms vanish by support, and \(Lu_g=0\). Smooth approximation gives (11) for \(H^{1/2}\) traces. Nothing is extended homogeneously into material.

**4. Global propagation in the actual exterior gives the required modulus.**

Take
\[
 \Omega=B_{53/k}\setminus\overline B,\qquad
 B_{r_o}(x_o),\quad x_o=(51/k)e_1,\quad r_o=1/(4k).
\]
The observed ball lies strictly inside the measured annulus and \(\Omega\). The domain is connected and has a smooth, hence Lipschitz, complete boundary. This uses actual exterior connectedness and the obstacle-free region outside \(44/k\), not a solution inside \(B\). Fix Lipschitz chart constants \(\rho_0,M_0\) for this \(\Omega\). Write \(\|\cdot\|_{H^1_{\rho_0}}\) and \(\|\cdot\|_{L^2_{\rho_0}}\) for ARRV's dimensionally normalized volume norms.

Use finite constants
\[
 \|E_B^+g\|_{H^1_{\rho_0}(\Omega)}\le P_B\|g\|_H,
 \qquad Q_B=\rho_0^{-3/2},\qquad
 S_B=\left(\int_{\Gamma_B}\|\mathcal P_B(y)\|_X^2dS_B\right)^{1/2}>0.
                                                                    \tag{12}
\]
The first is the actual full outgoing Dirichlet inverse plus a bounded trace lift; native9c provides that construction at every fixed smooth body. More explicitly, let \(C_{\rm lift}\) bound a trace right inverse into \(H^1_{\rho_0}(\Omega)\), \(K_{\rm inv}\) bound the complete zero-inner-trace variational inverse with the exact outgoing sphere DtN at \(53/k\), and \(M_{\rm form}\) bound its form from \(H^1_{\rho_0}\) into that test-space dual. One can take \(P_B=C_{\rm lift}(1+K_{\rm inv}M_{\rm form})\). These are forward quantities; no inverse observation price is concealed in them. The construction does not discard shell resonances. The last is a legitimate complete-kernel bound \(\|O_B\|_{H\to X}\le S_B\), because \(\|g\|_{L^2}\le\|g\|_H\). It is a majorant, not an alternative norm. Also
\(\|u_g\|_{L^2_{\rho_0}(B_{r_o}(x_o))}\le Q_B\|O_Bg\|_X\), directly from (4).

The primary estimate used here is ARRV **Theorem 5.3**, global propagation from an interior ball with an \(H^1\) a priori bound on a bounded connected Lipschitz domain. Its hypotheses permit \(A=I,c=k^2\), zero forcing and the present geometry. Its constants depend on the Lipschitz and ball scales, normalized volume, ellipticity and \(k\rho_0\). Apply it to real and imaginary parts. Unlike the previous use of Theorem 1.7, this step reaches the entire domain in \(L^2\). [ARRV, arXiv:0907.2882v1, Theorem 5.3 and (5.29)–(5.43)](https://arxiv.org/pdf/0907.2882v1).

For \(h=\|g\|_H\), \(\delta=\|O_Bg\|_X>0\), use the enlarged allowed a priori bound \(E=P_Bh+Q_B\delta\) and data bound \(\eta=Q_B\delta\). Then \(\eta<E\), even when the measured norm is not small. Take the zero-forcing limit in the theorem. It and the normalized-to-ordinary \(L^2\) conversion give
\[
 \|u_g\|_{L^2(\Omega)}
 \le C_G\frac{P_Bh+Q_B\delta}
                {[\log(1+P_Bh/(Q_B\delta))]^\mu},\qquad
 C_G=\sqrt2\rho_0^{3/2}C_{\rm ARRV}.                              \tag{13}
\]
A harmless enlargement of \(C_{\rm ARRV}\) covers the same component conventions. For \(\delta=0\), uniqueness gives \(g=0\), or (13) is read by its zero limit. One admissible exponent from the paper's cone-chain proof in dimension three is \(\mu=2/(6D+11)\), with \(D=\log\alpha/\log q_{\rm cone}>0\); \(\alpha\in(0,1)\) is the fixed-ratio three-sphere exponent and \(q_{\rm cone}=(1-\sin\theta)/(1+\sin\theta)\) is its allowed boundary-cone contraction. These are constructed from the fixed geometric/coefficient data, not fitted from singular values. The entrance-chain exponent and all scale conversions remain in \(C_G\).

Combine (11)–(13) and \(\delta\le S_Bh\). Define, once for all tolerances,
\[
 c_B=P_B/Q_B>0,\qquad D_a=C_GF_a(P_B+Q_BS_B)>0.
\]
The carrying source-functional bound is
\[
 \boxed{\quad
 |\langle g,a\rangle|
 \le D_a\|g\|_H
       [\log(1+c_B\|g\|_H/\|O_Bg\|_X)]^{-\mu}.
 \quad}                                                           \tag{14}
\]
All of its factors are now attached to actual source, geometry or **forward** operators. No unknown dual inverse, guessed singular coefficient, analyticity radius for compact support, or diagonal spherical Gram appears in its constants. Complex trace tests in (14) are mathematical tests, not extra physical incident waves or complex wall velocities.

**5. Weighted tails and upper price, with all quantifiers.**

Let \(O_Bu_j=\sigma_jv_j\) use the exact norms (4) and \(H\), and write \(J_H^{-1}a=\sum_jb_ju_j\). If \(g\) is in the spectral subspace \(\sigma_j\le s\), then \(\|O_Bg\|_X\le s\|g\|_H\). Taking the supremum of (14) over its unit ball proves (1). This is an estimate for this source's actual spectral projection; it is not a decay estimate for \(\sigma_j\) standing in for \(b_j\).

Set \(\Phi_a(t)=\min\{m,D_a[\log(1+c_B/t)]^{-\mu}\}\). The following upper bound for the other requested quantity involves only these actual constants:
\[
 \boxed{\quad
 W_a(s)^2\le \overline W_a(s)^2
 :=\frac{m^2}{S_B^2}+2\int_s^{S_B}\frac{\Phi_a(t)^2}{t^3}\,dt
 \le\frac{m^2}{s^2},\qquad 0<s\le S_B.
 \quad}                                                           \tag{15}
\]
For precision, if \(F(t)=E_a(t)^2\), Stieltjes integration gives
\[
 W_a(s)^2=\frac{m^2}{S_B^2}-\frac{F(s)}{s^2}
                         +2\int_s^{S_B}\frac{F(t)}{t^3}dt.
\]
The convention \(E_a(s)\) includes \(\sigma_j=s\) and \(W_a(s)\) excludes it, so this formula also handles multiplicities and threshold atoms. Since all singular values are at most \(S_B\), \(F(S_B)=m^2\). Dropping the negative term and using (1) proves (15).

For every \(0<\varepsilon<m\), take \(s_\varepsilon\) from (2). The finite spectral cutoff with Riesz vector \(\sum_{\sigma_j>s_\varepsilon}(b_j/\sigma_j)v_j\) is a legitimate dual, has error at most \(\varepsilon\), and norm at most \(\overline W_a(s_\varepsilon)\). This proves (2). It selects an actual lift by the actual operator's spectral calculus; it does not claim its coefficients have been computed.

There is also a non-spectral certificate. If \(\|O_Bg\|_X/\|g\|_H\le s_\varepsilon\), (14) bounds the pairing by \(\varepsilon\|g\|_H\). Otherwise the elementary bound \(|\langle g,a\rangle|\le m\|g\|_H\) bounds it by \((m/s_\varepsilon)\|O_Bg\|_X\). Hence for all \(g\),
\[
 |\langle g,a\rangle|\le\varepsilon\|g\|_H
                    +(m/s_\varepsilon)\|O_Bg\|_X .
\]
Hahn–Banach separation gives the last upper bound in (2) directly in \(H'\) and \(X^*\). Thus the conclusion is not merely a generic reformulation in unknown singular data. For \(\varepsilon\ge m\), the price is zero as before.

**6. What this now controls in the normalized numerator.**

Let \(\mathcal U_\varepsilon=\overline W_a(s_\varepsilon)\), or use the larger explicit exponential in (2). Choose the cutoff lift, or the minimum-norm lift. Its norm \(M_\varepsilon\) is at most \(\mathcal U_\varepsilon\), and its error is at most \(\varepsilon\). Since the actual residual is \(R=-O_BT\),
\[
 |\lambda_\varepsilon(R)|\ge n_0-\|T\|_H\varepsilon.
\]
For \(0<\varepsilon\le n_0/(2\|T\|_H)\), after choosing the sign of the real dual,
\[
 \frac{|\lambda_\varepsilon(R)|}{M_\varepsilon}
      \ge\frac{n_0}{2\mathcal U_\varepsilon}>0.                    \tag{16}
\]
In particular any \(0<\eta_\varepsilon\le\min\{1/2,n_0/(4e\mathcal U_\varepsilon)\}\) leaves useful normalized numerator at least \(n_0/(4\mathcal U_\varepsilon)\). This is a genuine sufficient **joint** tolerance schedule. It is very small: the coarse certificate allows \(\eta_\varepsilon\) of exponential order in \(-\varepsilon^{-1/\mu}\). It does not restore a positive numerator at a fixed relative physical tolerance; the previous polynomial lower bound still forces that failure as \(\varepsilon\to0\).

The same dual still has
\[
 a_D^\varepsilon=T_{DB}^*a+O_{H'}(\varepsilon),\qquad
 L_B^*\lambda_\varepsilon=-\Re(q_B\overline{r_\varepsilon}),\qquad
 L_D^*\lambda_\varepsilon=\Re(q_D\overline{T_{DB}^*a})+O(\varepsilon).
\]
Every already paid coupled trace column retains \(A_D^*T_{DB}^*a-A_B^*a+O(\varepsilon)\). All are divided by the same \(M_\varepsilon\); the constants include their actual bounded trace/multiplier maps, physical normals and areas. The inner leading term has not been proved zero, and no physical correction cost follows by omitting it. This note neither settles closurephase's real actuator approximation nor its ordinary kernel question, and claims no physical obstruction or no-go.

**7. Cost and scope ledger.**

| Quantity | Fixed input/cost and quantifier |
|---|---|
| \(a,m,n_0,T\) | The original actual \(q_B\), fixed occupied \(J>0\) chart and original bump, physical area and current inner field. They are fixed before \(\varepsilon\). |
| \(F_a\) | Exact source integral (9), or finite bound (10); current \(q_B\) through two tangential derivatives, patch radius, collar reach, curvature and metric derivatives, cutoff derivatives. No Gevrey assumption is needed here. |
| \(P_B\) | Full current outer outgoing inverse on every boundary trace, trace-lift norm, truncation at \(53/k\) and normalization. Fixed-body finiteness, not an h-uniform or moving-body estimate. |
| \(S_B\) | Full separated Poisson/FF4 kernel integral in (12), including the complete Cartesian Gram convention. Low and high modes are both retained. |
| \(Q_B,C_G,\mu\) | Actual observation ball, \(\rho_0,M_0,|\Omega|/\rho_0^3,r_o/\rho_0,k\rho_0\), the global propagation chain/cones, and real/complex norm conversion. No unnoticed numerical constant or favorable geometric uniformity. |
| \(Q_q,B_q,A_a,B_a\) | Additional actual analytic/Gevrey information, with chart, coefficient, support and full solution-norm costs. Used to answer the regularity question; not needed to make (1)–(2) valid. |
| \(T_{DB}^*,A_D,A_B\) | The complete forced inner transpose and any already authorized columns. They remain separate physical consumers with their own fixed norms. |

The required source condition for this upper certificate is only a finite collar lift \(\varphi_a\) with zero value, conormal \(a\), and \(L\varphi_a\in L^2\). It is explicitly satisfied here by (8)–(10), not merely postulated. Thus an upper certificate is no longer missing. What remains unproved is a **sharper Gevrey rate**, evaluation of the constants if numerical usefulness is required, and any physical consumer meeting its complete cost and transpose conditions. Analytic kernel bounds or Gevrey Fourier decay alone still do not establish a better estimate in the actual singular basis.

**One useful next question, not dispatched.** For this same analytic \(B\) and original Gevrey-two \(a\), can the collar lift be replaced by a quantitatively controlled Cauchy-jet family \(\varphi_\tau\) with the same value/conormal, whose forcing has \(L^2\) norm at most \(C e^{-c/\tau}\) within distance \(\tau\) of the wall and at most \(C\tau^{-N}\) outside that layer, uniformly as \(\tau\downarrow0\)? Coupled to the already explicit boundary-cone propagation exponent \(D\), that particular source estimate would yield a stretched-exponential tail in \([\log(1/s)]^{1/(D+1)}\). This family and sharper rate have **not** been established here. The question targets an actual source extension with stated norms and support, rather than singular-value decay or a new physical body.

Direct source scopes, reuse of the previous full ledgers, truncations and primary-reading limits are in [WEIGHTED_SPECTRAL_TAILS_READ_LEDGER.md](WEIGHTED_SPECTRAL_TAILS_READ_LEDGER.md). No Goal tools, actors, gate/fact submission, credentials/private memory, mathematical computation, shared-store mutation, publication or automatic successor were used. All originals remain immutable.
