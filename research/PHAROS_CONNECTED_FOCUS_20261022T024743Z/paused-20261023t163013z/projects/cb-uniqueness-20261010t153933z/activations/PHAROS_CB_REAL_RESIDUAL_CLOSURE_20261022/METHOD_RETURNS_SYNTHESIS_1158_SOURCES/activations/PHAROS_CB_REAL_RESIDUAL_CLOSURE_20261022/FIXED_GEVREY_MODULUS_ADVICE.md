ADVICE_ONLY — sub69 — 2026-10-23 UTC — execution_backend: PHAROS.

**The actuator conversion can be sharpened.** For the same independently fixed ambient smoother, a direct ambient Fourier construction gives the cutoff envelope (4) below. The accepted proof's actual \(H^4\) Green-solution bound, through its \(H^{5/2}\) normal trace, supports the explicit upper modulus
\[
\boxed{\quad \omega(t)=O\bigl([\log(1/t)]^{-3\gamma/2}\bigr),\qquad t\downarrow0.\quad} \tag{1}
\]
Using only the printed \(C^1\) kernel estimate gives the weaker exponent \(\gamma\). Both improve the previous finite-order ambient-extension estimate. These are advisory upper constructions, **not optimal rates or lower obstructions**. The exact finite-source signed discrepancy remains outside this conversion. No power certificate for the complete frozen residual, nonlinear renewal, or exact CB pair is established.

**Keep the actuator and its width unchanged.** Use precisely
\[
S_Ev=\chi_E e^{-\tau_E\langle D\rangle^{1/\gamma}}v,
\qquad \gamma>1,\quad \tau_E>0,
\]
from ACTUAL_NEAR_ANNIHILATOR_PRICE_ADVICE.md. The fixed cutoffs equal one on the complete walls and have the prescribed support inside \(44/k\). All Fourier frequencies below use the convention \(e^{-ix\cdot\xi}\), so there is no suppressed \(2\pi\) rescaling of \(\tau_E\). Let \(A\) be the complete two-wall actuator, \(\mathcal B=A/M\), \(M\ge\max(1,\|A\|)\), and \(P_t=\mathbf1_{[0,t]}(\mathcal B\mathcal B^*)\). Only the outer slot is used; choose its minus sign so \(Au=A_Bf\). The full real master observation, including every FF4 direction, stays fixed. For every actual actuator input,
\[
\|P_tH\|_X\le\|H-Au\|_X+M\sqrt t\,\|u\|_{L^2}. \tag{2}
\]
The normalization \(M\), potentially depending on the frozen inner design and \(h\), cannot be dropped.

**A single priced preimage at each accuracy.** On the actual complete outer wall \(\Sigma\), put \(K(y)=q_B(y)\operatorname{Obs}P_{B,y}\in Y^+\). Let
\(H=\int_\Sigma K\,d\mu\), where \(\mu\) is a specified real finite signed measure and \(m=\|\mu\|_{\rm TV}\). This is the source form actually occupied by native34's limiting leading term, including its passive component.

Choose once a real radial nonzero \(\vartheta\in C_c^\infty(B_{1/2}(0))\) with positive integral. With unitary Fourier transform, set
\[
\psi=|\mathcal F^{-1}\vartheta|^2,\quad
c_\psi=\int_{\mathbb R^2}\psi(u,0)\,du>0,\quad
C_\psi=\|\psi\|_{L^2(\mathbb R^3)}/c_\psi.
\]
Then \(\psi\) is real, radial, nonnegative and Schwartz, and \(\operatorname{supp}\widehat\psi\subset\{|\xi|\le1\}\). For \(N\ge N_0\ge1\), define
\[
V_N(x)=\frac{N^2}{c_\psi}\int_\Sigma\psi(N(x-y))\nu(y)\,d\mu(y),
\qquad v_N=e^{\tau_B\langle D\rangle^{1/\gamma}}V_N.
\]
These are real vector fields. Their ambient Fourier support is contained in the exact cutoff \(\{|\xi|\le N\}\), so
\[
S_Bv_N=\chi_BV_N,\qquad
\boxed{\ \|v_N\|_2\le C_\psi m N^{1/2}
       \exp\!\left[\tau_B(1+N^2)^{1/(2\gamma)}\right].\ } \tag{3}
\]
Indeed \(\|N^2\psi(N\cdot)\|_2=N^{1/2}\|\psi\|_2\); integrate against total variation and use the multiplier maximum on the exact support. Thus one \(v_N\) is an actual preimage in the **unchanged** input Hilbert space, shared across every derivative order. Moreover \(\|\chi_BV_N\|_{C^j}\le C_{\chi,\psi,j}mN^{j+2}\) for each fixed \(j\). This is an ordinary outer test; it does not assert a constrained phase-profile mean condition or execute a nonlinear step.

The induced normal velocity is \(f_N=V_N\cdot\nu\). Fubini gives \(A_Bf_N=\int T_NK\,d\mu\), where
\[
T_NK(y)=\frac{N^2}{c_\psi}\int_\Sigma
 \psi(N(x-y))\,[\nu(x)\cdot\nu(y)]K(x)\,dS_x.
\]
No physical-area factor is lost. In a tangent graph \(x=y+u+g_y(u)\nu(y)\), the product
\([\nu(x)\cdot\nu(y)]dS_x=du\) is exact. Since \(g_y(0)=Dg_y(0)=0\) and \(\psi\) is even in the normal coordinate, replacing \(\psi(Nu,Ng_y(u))\) by \(\psi(Nu,0)\) costs \(O(N^{-2})\|K\|_\infty\), uniformly in \(y\). This follows from the second normal derivative, \(g_y(u)=O(|u|^2)\), and a finite Schwartz moment. Parts outside the fixed graph are also \(O(N^{-2})\), using positive chart separation and a fourth-or-higher Schwartz decay bound. All constants depend on the fixed whole-wall graph radius, curvature, area and kernel norms.

For the flat term set \(\rho(u)=\psi(u,0)/c_\psi\), with integral one. Its nonunitary Fourier symbol satisfies
\(|1-\widehat\rho(\eta)|\le C_\rho\min(|\eta|^2,1)\). For a chart-localized \(Y^+\)-valued \(f\), Fourier Cauchy–Schwarz gives
\[
\left\|f(0)-\int N^2\rho(Nu)f(u)\,du\right\|_{Y^+}
\le(2\pi)^{-1}
\left[\int_{\mathbb R^2}\frac{|1-\widehat\rho(\xi/N)|^2}
 {(1+|\xi|^2)^{5/2}}\,d\xi\right]^{1/2}\|f\|_{H^{5/2}}
\le C N^{-3/2}\|f\|_{H^{5/2}}.
\]
Splitting at \(|\xi|=N\) makes both squared integrals \(O(N^{-3})\); no endpoint Hölder embedding is presumed. Combining the graph and flat estimates gives
\(\|H-A_Bf_N\|_{Y^+}\le C_{\rm app}mN^{-3/2}\).

**Why that source norm is available here.** Native34 P§2, especially P(5)–P(10), bounds the complete Green solutions in \(H^4\) in the physical source variable, separately for every observer derivative entering the full \(Y^+\) norm. Normal trace gives \(H^{5/2}(\Sigma)\); integrating those bounds over the observation annulus/sphere gives the corresponding Hilbert-valued source norm. Multiplication by the fixed smooth original \(q_B\) and finite chart cutoffs preserves it. A concrete constant ledger is the full inverse \(K_0\), the native nested-collar \(H^4\) constant, normal-trace/chart constants, \(\|q_B\|_{C^3}\), and the squared-integrated norms of the same separated Green/plane loads. These are fixed original-body quantities; their numerical values were not supplied or evaluated. This extraction and the Fourier argument are new advice, not a newly accepted strengthening of native34. P§2's displayed \(C^1\) bound alone instead yields \(C_{\rm app,1}m/N\).

Consequently the most informative justified upper certificate is the **explicit cutoff envelope**
\[
\boxed{\quad
\|P_tH\|_X\le m\inf_{N\ge N_0}
\left\{C_{\rm app}N^{-3/2}
 +MC_\psi\sqrt t\,N^{1/2}
 e^{\tau_B(1+N^2)^{1/(2\gamma)}}\right\}
=:m\Omega(t).\quad} \tag{4}
\]
Take its minimum with \(m\|K\|_\infty\) if useful. This retains the actual width and normalization. For example, let \(L=\log(1/t)\) and, when \(L\ge4\tau_B(1+N_0^2)^{1/(2\gamma)}\), choose exactly
\[
N(t)=\sqrt{\left(\frac{L}{4\tau_B}\right)^{2\gamma}-1}.
\]
The product \(\sqrt t\,e^{\tau_B(1+N(t)^2)^{1/(2\gamma)}}\) in (4) is then exactly \(t^{1/4}\), and
\[
\Omega(t)\le C_{\rm app}N(t)^{-3/2}
       +MC_\psi N(t)^{1/2}t^{1/4}.
\]
This proves (1), with constants retaining \(M,\tau_B,\gamma,N_0\). At \(t=0\), letting \(N\to\infty\) in (2) proves \(P_0H=0\). No width is decreased as \(t\) decreases. Higher fixed Sobolev inputs plus appropriately higher-order approximants could improve the logarithmic power; there is no optimization over derivative order using untracked constants here.

**Native34 occupancy and the frozen-gap debit.** In its own notation,
\[
\mu_*=-J\delta_y-r_*dS,\quad m_*=J+|r_*|\operatorname{area}(\Sigma),
\quad Z=K\mu_*,\quad e_L=\|s^2\operatorname{Obs}L_\delta\|_X.
\]
The accepted lower signal gives \(s^2\delta m_*\le(2m_*/z)e_L\). Hence, with
\(G_\delta=s^2(\operatorname{Obs}L_\delta-\delta Z)\),
\[
\|P_t(s^2\operatorname{Obs}L_\delta)\|
\le\frac{2m_*}{z}e_L\Omega(t)+\|P_tG_\delta\|,
\qquad \|G_\delta\|_{Y^+}\le C_Ls^2\delta^2. \tag{5}
\]
This applies to native34's original \(B\), selected point and permitted initial gap interval. Matching those to a previously frozen first-H instance is a separate check. Its actual finite-source identity gives
\[
R_0=s^2\delta Z+\mathscr D_0,\qquad
\mathscr D_0=G_\delta+Q_{\rm src}+E_{\rm phys},
\]
so replace the final term of (5) by the **single signed** \(\|P_t\mathscr D_0\|\). The optional norm bound is \(C_Ls^2\delta^2+C_{\rm src}(\delta)s^3+\|E_{\rm phys}\|\), not a quadratic law or a lower floor. Actual-residual normalization additionally requires paid comparability with \(e_L\). The frozen \(\delta,n,h\) cannot be reselected as \(t\to0\).

At the updated wall, priceR2's AUTHOR decomposition can be used at exactly its stated scope:
\[
R_a=K_a\mu_a^r+\Delta_a,\qquad
\Delta_a=s^2A_{\rm gap}+Q_{\rm src}+E_{\rm phys}
 +(K_0-K_a)\mu_0^r+aV_a-\int_0^aV_u\,du.
\]
Here \(\mu_a^r=(\Psi_a)_\#\mu_0^r-a v_a\,dS_a\) is its explicitly defined real measure, using the actual current \(q_a\) and Poisson kernel. Retain the complete physical term
\[
E_{\rm phys}=-\operatorname{Obs}\big[(v_h^{\rm bg}-U_{C_\delta})
 +(\widehat H_h-H_n)c_h+H_n(c_h-c_n)\big],
\quad
c_h-c_n=\widehat M_h^{-1}
 [(\widehat b_h-b_n)+ik(\widehat G_h-G_n)c_n].
\]
Thus the actuator-only conclusion is
\[
\boxed{\ \|P_{a,t}R_a\|\le
 \|\mu_a^r\|_{\rm TV}\Omega_a(t)+\|P_{a,t}\Delta_a\|.\ } \tag{6}
\]
Its author kernel construction P§4 supplies analogous trace ingredients, but is not an accepted predecessor. A bound \(\|\mu_a^r\|_{\rm TV}\le M_1e_a\) must retain its actual justification and constants. No success of the signed-discrepancy test is assumed to smooth the measure. Optical correction, if used, subtracts its exact field from \(\Delta_a\); it does not remove that term. Closureadjoint and closureprice retain ownership of its physical interpolation and phase analysis.

**What this does not infer from analyticity.** Native34's actual angular heat time is
\(\sqrt{\eta}=\min\{1,\varepsilon z\sigma^3/[12(1+C_{\rm an})]\}\), with
\(\sigma=\min\{\sigma_0,\varepsilon z/[12(1+C_{\rm loc})]\}\).
It shrinks with accuracy. The bounds \(C_j\varepsilon^{-j-2}\), with arbitrary smooth bump/collar constants, do not give the unchanged ambient exponential norm. The construction above supplies alternative real controls for the **same source**, rather than assuming such a norm for those native profiles.

A faster upper modulus remains possible. For instance, a separately proved compatible approximation with error \(Cme^{-aN^{1/\gamma}}\) and preimage price \(CmN^p e^{bN^{1/\gamma}}\), at independently fixed positive widths \(a,b\), would give \(t^{a/[2(a+b)]}\) with a logarithmic prefactor, or any strictly smaller positive power. Actual occupancy of such a pair of estimates is not supplied here; analytic membership alone does not price the necessary source/chart/filter constants. In particular (1) is no evidence against a power estimate.

Complete attached documentary ledger: [READ_SCOPE.md](../../subagents/sub69/FIXED_GEVREY_READBACK/READ_SCOPE.md) and [SOURCES.sha256](../../subagents/sub69/FIXED_GEVREY_READBACK/SOURCES.sha256). These include every file substantively read, exact partial scopes, fresh native readback, truncation limits and hashes. Previous reports are preserved; no fact submission, new actor, mathematical machine computation, private worker-memory access, Goal/model/account change or frozen edit occurred. The original exact physical task remains open.
