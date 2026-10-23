ADVICE_ONLY — sub69 — 2026-10-23 UTC — execution_backend: PHAROS.

**Yes, for the measure-to-actuator interface on the single frozen first-H outer wall.** There is a real construction with
\[
 \|K_+\mu-A_+u_N\|_{Y^+}\le C_{\rm app}m e^{-aN^{1/\gamma}},
 \qquad
 \|u_N\|_{\mathcal H}\le C_{\rm pre}mN e^{bN^{1/\gamma}},             \tag{1}
\]
where \(m=\|\mu\|_{\rm TV}\), and \(a,b>0\) and all constants are fixed independently of \(N,t,\mu\). The input smoother, its width, and the physical design are unchanged. The construction uses signed surface Fourier reproduction, followed by a fixed collar extension and an ambient Fourier cutoff. It avoids the curvature bias of the previous positive ambient mollifier.

The needed all-order source estimate is specified and derived below from the complete exterior inverse and the actual analytic embedding of this particular \(B^+\). This is a new advisory deduction, requiring a worker's whole proof and verification before it becomes a fact. It is not a direct assertion of the R18 theorem on a different family. The resulting spectral power estimate applies to \(K_+\mu\). For the complete physical residual it still has the single signed discrepancy term in (27). Neither an optimal price nor a lower bound is established.

**The frozen objects and the precise regularity input.** Write \(a_H>0\) for ac6's already executed amplitude and \(f_H\) for its once-selected finite real trigonometric polynomial. Its actual output surface is
\[
 \Sigma_+=\partial B^+,
 \quad Y_+(u)=Y_0(u)+a_H f_H(u)\nu_0(u),\quad u=(\theta,\phi)\in\mathbb T^2,
 \quad J_+(u)=|\partial_1Y_+\times\partial_2Y_+|>0.                 \tag{2}
\]
This is an analytic embedding because all factors in (2) are finite trigonometric polynomials. The ambient map used in the earlier physical update may have a merely smooth collar cutoff; that does not alter the surface formula (2). In contrast, ac6's entire eligible class allows arbitrary smooth heights. The argument here does not give a uniform exponential estimate on that class or on future unqualified walls.

Keep the fixed observer \(Y^+=H^2(\{46/k<|x|<54/k\})\oplus H^2(S^2)\), with complete FF4, and its restriction to the master real Hilbert space \(X\). Put
\[
 q_+(y)=\partial_{\nu_+}U_{B^+}(y),\qquad
 \kappa_+(y)=\operatorname{Obs}P_{B^+,y},\qquad
 \mathcal K(u)=q_+(Y_+(u))\kappa_+(Y_+(u)),
 \quad K_+\mu=\int_{\Sigma_+}q_+\kappa_+\,d\mu .                  \tag{3}
\]
The Poisson column is per unit **physical area**. Sufficient input, at the same order \(\gamma>1\) as the actuator, is a pair of bounds
\[
 \begin{split}
 \|\partial_u^\alpha(q_+\circ Y_+)\|_\infty
     &\le Q B_q^{|\alpha|}(|\alpha|!)^\gamma,\\
 \|\partial_u^\alpha(\kappa_+\circ Y_+)\|_{L^\infty(\mathbb T^2;Y^+)}
     &\le P B_P^{|\alpha|}(|\alpha|!)^\gamma .
 \end{split}                                                        \tag{4}
\]
Then, by Leibniz,
\[
 \|\partial_u^\alpha\mathcal K\|_{L^\infty(Y^+)}
       \le QP(B_q+B_P)^{|\alpha|}(|\alpha|!)^\gamma .                \tag{5}
\]
The geometric input also includes a fixed tubular collar, its positive Jacobian bounds, and quantitative Gevrey pairs for its coordinate maps and inverses, \(\nu_+\), and \(1/J_+\). These must hold on actual neighborhoods of the cutoff supports. Only the area density is divided; zeros of \(q_+\) cause no problem. There is no phase-chart inverse and no additional physical illumination.

**How to pay (4) on this actual surface.** The following is a finite recipe, rather than the premise “the kernel is analytic.”

* The coefficients and degree of the fixed polynomial \(Y_+\), its positive real area lower bound \(j_*\), the ac6 reach and support reserves, and \(k\) supply the geometry. For example, for any finite trigonometric polynomial \(T\), its complex-strip bound is at most \(\sum_\ell |T_\ell|e^{\rho|\ell|_1}\). Apply this also to \(S=\partial_1Y_+\times\partial_2Y_+\) and \(D=S\cdot S\). Choose one positive \(\rho\le1\) with
  \[
   \rho\sum_\ell |D_\ell|\,|\ell|_1 e^{|\ell|_1}\le j_*^2/2.       \tag{6}
  \]
  Then \(D\) stays in the right half-plane on the strip, \(J_+=\sqrt D\) has its positive branch, and \(|1/J_+|\le\sqrt2/j_*\). Cauchy gives explicit analytic derivative pairs for \(Y_+,J_+,1/J_+,\nu_+\). All finite coefficient sums use the frozen \(a_H,f_H\); no new profile is selected.
* Choose a two-sided tubular width \(w>0\) inside the positive reach and the open region where the **existing** actuator cutoff \(\chi_B\) equals one. It is chosen once, independent of approximation accuracy. In \(F(u,r)=Y_+(u)+r\nu_+(u)\), retain
  \[
   dx=J_+(u)W(u,r)\,du\,dr,
   \quad 0<W_*\le W(u,r)\le W^*,\quad |r|\le w.                  \tag{7}
  \]
  Analytic matrix inversion and (6), after a fixed strip restriction, price the flattened coefficients. Coordinate inverse bounds are quantitative: if \(\|DF^{-1}\|\le L\), \(\|D^2F\|\le H\) on a complex chart of radius \(R\), a contraction on radius \(r_z\le\min(R/2,(4LH)^{-1})\) gives inverse charts on radius \(r_x=r_z/(4L)\), with their Cauchy derivative bounds. A finite covering and fixed positive overlap margins suffice. This is a coordinate construction on the already fixed body, not a physical modification.
* On \(\Omega_+=B_{45/k}\setminus\overline {B^+}\), let \(\mathscr A_+\) be the full weak outgoing operator with the **complete** sphere DtN, and retain \(K_{\rm ext}=\|\mathscr A_+^{-1}\|\). Ac6's complete outer inverse and finite pullback equivalence give such a bound. No cavity complement, finite harmonic truncation or small-gap shell inverse is substituted. The original-plane load is \(\ell_p\). For the observer use the complete loads
  \[
   \ell_x(v)=\langle\partial_r\Phi_k(x-\cdot)-\Lambda_{45}\Phi_k(x-\cdot),\operatorname{Tr}v\rangle,
   \quad
   \ell_\omega(v)=\langle\partial_r p_\omega-\Lambda_{45}p_\omega,\operatorname{Tr}v\rangle,
   \quad p_\omega(z)=e^{-ik\omega\cdot z}.                         \tag{8}
  \]
  Define \(L_{\rm obs}\) as the square root of the sum of integrals of the squared \(V^*\)-norms of all \(x\)-derivatives through order two of \(\ell_x\) on \(A^+\), and of the function, covariant gradient and Hessian of \(\ell_\omega\) on the entire sphere. The observer-sphere distance is at least \(1/k\). Trace constants, \(\|\Lambda_{45}\|\), this separation, the sphere radius and the fixed observer measures bound \(L_{\rm obs}\). These indexed planes are mathematical kernel tests, not new physical incidences.
* On each fixed fluid-side source chart, the zero-wall solution \(u^\ell=\mathscr A_+^{-1}\ell\) has an actual local \(H^2\) entrance
  \[
       E_\ell\le C_{\rm st}C_{\rm pull}K_{\rm ext}\|\ell\|.        \tag{9}
  \]
  The local coefficients have a paid pair \((H_c,A_c)\), positive ellipticity, and fixed chart radius. R18's **internal** P.1–P.4 recursion can be rerun with these coefficients and this entrance. In its notation, take zero forcing, \(A_F=1\),
  \[
   C_5=10^6C_D(1+H_c),\quad
   \lambda=16(1+C_5)(1+A_cR+R),\quad
   M_{\rm rec}=\lambda^2\max(1,4C_5)E_\ell.                     \tag{10}
  \]
  Its divided-coefficient pairs \((H_N,A_N)\) give
  \(B=\max(1,2\lambda/R,2A_N,1)\), \(\vartheta=\max(2,80H_N)\), \(D_0=B\vartheta\), and \(H_U=\max(M_{\rm rec},E_\ell)\). With \(J_{\gamma,j}=\sup_{n\ge0}2^{-n}((n+j)!/n!)^\gamma\), the field pair is
  \[
    A_U=C_SR^{-3/2}H_UD_0^2J_{\gamma,2},\qquad B_U=2D_0.
  \]
  If \((H_\nu,B_\nu)\) prices the conormal factor, its scalar trace pair is
  \[
    A_\partial=H_\nu A_UB_UJ_{\gamma,1},\qquad
    B_\partial=B_\nu+2B_U.                                     \tag{11}
  \]
  Thus the amplitude is linear in the **nonzero** entrance (9); the growth constant is independent of that amplitude. The finite admissibility constant \(C_D\), the radius choice and the tangential and normal inductions are explicitly given in R18 P.2–P.3. This argument uses the actual \(B^+\) as its fixed local reference; it does not impose a new small graph or decrease ac6's \(\delta\).

For \(\ell_p\), (11) prices the actual \(q_+\). For \(\ell_x\), the solution is the complete zero-wall Green function in the source variable; its physical normal trace is \(P_{B^+,y}(x)\). For \(\ell_\omega\), that trace is exactly the FF4 kernel, with no additional \(4\pi\) factor. The same inverse is independent of the observation index. Apply (9)–(11) to the index derivatives in \(L_{\rm obs}\), then integrate their squares. This proves (4) with, schematically but with the preceding constant recipe,
\[
 Q\le C_\partial K_{\rm ext}\|\ell_p\|,
 \qquad P\le C_\partial K_{\rm ext}L_{\rm obs}.                   \tag{12}
\]
All finite covering/coordinate factors are retained in \(C_\partial,B_q,B_P\). In particular the source amplitude in (5) can carry \(K_{\rm ext}^2\). These are finite symbolic recipes in the frozen data; their numerical values and nonlinear affordability have not been evaluated. A finite \(H^4\) estimate alone does not give (4); the factorial recursion is the added input. R18 P.6 is the primary complete-source mechanism, and native34 P§2 supplies the same actual Green-load/FF4 identification in this observer norm. Its global theorem is not silently transplanted. No inward continuation of the new \(U_{B^+}\) into the housing is used.

**Exact surface moments replace the low-order mollifier.** Push a real finite measure \(\mu\) on \(\Sigma_+\) to \(\bar\mu=(Y_+^{-1})_\#\mu\) on the flat torus. Use the conventions
\[
 \widehat\mu(\ell)=\int e^{-i\ell\cdot u}\,d\bar\mu(u),\qquad
 R_N(u)=(2\pi)^{-2}\sum_{|\ell|_\infty\le N}\widehat\mu(\ell)e^{i\ell\cdot u},
 \qquad f_N(Y_+(u))=R_N(u)/J_+(u).                              \tag{13}
\]
These profiles are real: opposite Fourier coefficients are conjugates. They need not be positive. Their exact cutoff moments are
\[
 \int_{\mathbb T^2}e^{-i\ell\cdot u}R_N(u)\,du
 =\begin{cases}\widehat\mu(\ell),&|\ell|_\infty\le N,\\0,&|\ell|_\infty>N.\end{cases}             \tag{14}
\]
In particular \(\int_{\Sigma_+}f_NdS=\mu(\Sigma_+)\). These are exact trigonometric reproduction moments; no unproved Euclidean polynomial-moment condition is being attributed to a positive bump. All physical area cancels exactly once:
\[
 A_{B^+}f_N:=\operatorname{Obs}E_{B^+}(q_+f_N)
      =\int_{\mathbb T^2}\mathcal K(u)R_N(u)\,du.                 \tag{15}
\]
For a Fourier coefficient of (5), integrate by parts \(j\) times in a coordinate attaining \(|\ell|_\infty\). Its norm is bounded by
\(QP B_K^j(j!)^\gamma/|\ell|_\infty^j\), with \(B_K=B_q+B_P\). Taking \(j\) near \((|\ell|_\infty/(2B_K))^{1/\gamma}\), using \(j!\le j^j\), gives a paid positive exponential decay width. One conservative width, after enlarging the prefactor for the finitely many small modes, is
\[
 c_s=\frac{\log2}{2(2B_K)^{1/\gamma}}.
\]
Sum the two-dimensional Fourier tail and spend a strict margin, for instance \(a_s=c_s/2\). Equations (14)–(15) imply
\[
   \|K_+\mu-A_{B^+}f_N\|_{Y^+}\le C_s m e^{-a_sN^{1/\gamma}}.   \tag{16}
\]
The summation constant depends on \(\gamma,c_s,QP\). This is where source-variable regularity of the **whole observation-valued kernel** is needed; analyticity of individual observer functions without a common bound does not establish (16).

**A real ambient extension and its paid cutoff width.** Choose once a real Gevrey-\(\gamma\) function \(\rho\), equal to one near zero and supported in \((-w,w)\). In particular \(\rho(0)=1\), and record its derivative pair \((A_\rho,B_\rho)\) and \(\|\rho\|_2\). Define
\[
 F_N(F(u,r))=\rho(r)\frac{R_N(u)}{J_+(u)}\nu_+(u),
 \qquad F_N=0\quad\hbox{outside the tube}.                      \tag{17}
\]
Then \(F_N\cdot\nu_+=f_N\) exactly. The fixed cutoff is flat at its support edges. Its pair can be built from \(b(x)=e^{-x^{-1/(\gamma-1)}}\) on \(x>0\), zero otherwise, using two fixed transition intervals. R18 P.9 gives the Cauchy estimate for this function; rescaling introduces the inverse transition width into \(B_\rho\), and the positive denominator in the normalized transition belongs in \(A_\rho,B_\rho\). The same construction supplies a finite ambient chart partition. Both the width and its normalization are paid once. This auxiliary extension does not replace or shrink \(\chi_B,\tau_B\).

Using (7), actual area and Parseval gives the particularly useful polynomial price
\[
 \|F_N\|_2
 \le\sqrt{W^*/j_*}\,\|\rho\|_2\,\|R_N\|_{L^2(\mathbb T^2)}
 \le C_FmN,\qquad
 C_F=\frac3{2\pi}\sqrt{W^*/j_*}\,\|\rho\|_2,
 \quad N\ge1.                                                   \tag{18}
\]
No point-mass \(L^2\) norm is presumed, and no extension norm is left out.

It remains to show that ambient bandlimiting preserves (16) exponentially. This step cannot be replaced by a fixed Sobolev truncation estimate. On a fixed finite ambient chart partition, each summand of (17) is a fixed Gevrey amplitude times \(e^{i\ell\cdot u(x)}\), with \(|\ell|_\infty\le N\). Choose a fixed \(\kappa\ge1\) so large that
\[
 \sqrt2\,\max\|D_xu\|/\kappa\le1/2.                             \tag{19}
\]
All coordinate branches use their actual local inverse bounds above. For \(|\xi|\ge\kappa N\), the normalized phase
\(\varphi(x)=x\cdot\xi/|\xi|-(\ell/|\xi|)\cdot u(x)\)
has \(|\nabla\varphi|\ge1/2\). Its vector field
\(V=\nabla\varphi/|\nabla\varphi|^2\) has a common Gevrey pair \((A_V,B_V)\), independent of \(N,\ell,\xi\) in this region, by the paid composition and reciprocal rules.

Here is an explicit integration-by-parts payment. Suppose the fixed compact amplitude has pair \((A_b,B_b)\). Set
\[
 B_*\ge2\max(1,B_b,B_V),\qquad
 D_*\ge12(1+A_V)(B_*+B_V).
\]
For \(\mathcal T b=\operatorname{div}(Vb)\), Leibniz induction yields
\[
 \|\partial^\alpha\mathcal T^j b\|_\infty
 \le A_b B_*^{|\alpha|}D_*^j((|\alpha|+j)!)^\gamma.              \tag{20}
\]
For completeness the derivative terms in this induction, after division by the displayed factorial, are bounded by geometric sums in \(B_V/B_*\):
\(\binom n r/\binom{n+j+1}r^\gamma\le1\) for the \(V\cdot\nabla\) terms, and
\(\binom n r/\binom{n+j+1}{r+1}^\gamma\le1\) for the divergence terms. The three components cost at most
\(3A_V(B_*+B_V)/(D_*(1-B_V/B_*))<1\).
All amplitudes are supported strictly inside their charts, so there are no integration boundary terms. Repeated integration by parts bounds each ambient Fourier coefficient by
\(C_b(D_*/|\xi|)^j(j!)^\gamma\). Optimize \(j\) as for (16). Thus each mode has a uniform tail \(C_be^{-c_e|\xi|^{1/\gamma}}\), where, conservatively,
\(c_e=(\log2)/(2(2D_*)^{1/\gamma})>0\).

Let \(\Pi_{\kappa N}\) be the real ambient Fourier projection to \(|\xi|\le\kappa N\), with Fourier convention \(e^{-ix\cdot\xi}\), and put \(V_N=\Pi_{\kappa N}F_N\). Sum the \((2N+1)^2\) modes, then integrate the tail in three ambient dimensions. A fixed strict exponential margin absorbs the mode count and the radial integration factor, giving
\[
 \|V_N-F_N\|_\infty\le C_e m e^{-a_eN^{1/\gamma}},
 \qquad a_e=c_e\kappa^{1/\gamma}/4.                             \tag{21}
\]
All constants include the finite chart count, cutoff pairs, chart-support volumes and the positive overlap margins. In particular this argument does not infer (21) merely from the analyticity of each mode.

**Unchanged actuator, and the spectral certificate.** Retain exactly
\[
 S_Bv=\chi_B e^{-\tau_B\langle D\rangle^{1/\gamma}}v,
 \qquad v_N=e^{\tau_B\langle D\rangle^{1/\gamma}}V_N .           \tag{22}
\]
The compact Fourier support makes \(v_N\) an actual real \(L^2(\mathbb R^3;\mathbb R^3)\) preimage. Since \(\chi_B=1\) on the wall, its normal velocity there is \(V_N\cdot\nu_+\). Place \(-v_N\) in the outer slot and zero in the inner slot of the existing full derivative \(A_+\), so that \(A_+u_N=A_{B^+}(V_N\cdot\nu_+)\). Parseval and (18) give
\[
 \|u_N\|_2\le C_FmN\exp\{\tau_B(1+\kappa^2N^2)^{1/(2\gamma)}\}
 \le e^{\tau_B}C_FmN e^{bN^{1/\gamma}},
 \qquad b=\tau_B\kappa^{1/\gamma}>0.                            \tag{23}
\]
For the approximation error use (16), (21), and the **full** kernel bound
\[
 \|A_{B^+}((V_N-F_N)\cdot\nu_+)\|_{Y^+}
 \le \operatorname{area}(\Sigma_+)\,\|q_+\kappa_+\|_{L^\infty(Y^+)}
          \|V_N-F_N\|_\infty.
\]
This proves (1) with \(p=1\), \(a=\min(a_s,a_e)>0\), and the sum of those two explicitly described constants. The physical area, \(q_+\), complete inverse, observation loads, chart bounds and cutoff widths all remain in the result.

Take the original full two-wall normalization \(M\ge\max(1,\|A_+\|)\), \(\mathcal B_+=A_+/M\), and \(P_t=\mathbf1_{[0,t]}(\mathcal B_+\mathcal B_+^*)\). For the actual full real Hilbert operator,
\[
 \boxed{\quad
 \|P_tK_+\mu\|_X
 \le m\inf_{N\in\mathbb N,\,N\ge1}
   \{C_{\rm app}e^{-aN^{1/\gamma}}
       +M C_{\rm pre}\sqrt t\,N e^{bN^{1/\gamma}}\}
 =:m\Omega_+(t).\quad}                                        \tag{24}
\]
This uses \(\|P_tA_+u\|\le M\sqrt t\|u\|\). It retains the actual normalization even if its inner-body part is large. An independently chosen outer-only normalization would define a different spectral projector and must not silently replace this one.

Let \(L=\log(1/t)\). For large \(L\), choose \(N\) by rounding up
\(((L/2-\gamma\log L)/(a+b))^\gamma\). Rounding changes \(N^{1/\gamma}\) by a bounded amount. Consequently
\[
 \boxed{\quad
 \Omega_+(t)\le C\,t^\alpha[\log(1/t)]^{\gamma a/(a+b)},
 \qquad \alpha=\frac{a}{2(a+b)}>0.\quad}                         \tag{25}
\]
The constant includes \(M\) and all fixed data. For every \(0<\alpha'<\alpha\), this supplies \(\Omega_+(t)\le C_{\alpha'}t^{\alpha'}\) on \(0<t\le1\), with the bounded remaining interval handled by \(\|K_+\mu\|\le m\|q_+\kappa_+\|_\infty\). Letting \(N\to\infty\) at \(t=0\) gives \(P_0K_+\mu=0\). These are constructed upper certificates, not optimal exponents or an inverse lower bound.

**The actual residual retains its complete signed discrepancy.** Native34 prices the leading-source family on the **original** torus, with its own initial small-gap quantifiers. Its measure \(-J\delta_y-r_*dS\) is not automatically the measure of the frozen ac6 output, and its permitted initial choices do not authorize \(\delta(t),n(t),h(t)\).

If its initial data are independently matched to a physical source, the earlier decomposition remains \(R_0=s^2\delta Z+G_\delta+Q_{\rm src}+E_{\rm phys}\), where \(G_\delta=s^2(\operatorname{Obs}L_\delta-\delta Z)\). Its bound \(\|G_\delta\|\le C_Ls^2\delta^2\) is an upper allowance at the fixed gap. The different exact frozen-data decomposition below uses \(r_\delta,J_d\) and \(A_{\rm gap}\); it does not discard \(G_\delta\) by replacing the finite coefficients with their limits, and no matching of the two initial selections is presumed.

For the actual frozen ac6 instance, retain priceR2's exact, explicitly real source reduction at its AUTHOR scope. Put \(s=2\pi/n\), \(J_d=J_\delta(\theta_*+\pi)\), and use the actual finite passive coefficient \(r_\delta\), not \(r_*\):
\[
 \begin{split}
 \mu_0^r&=-s^2\delta[J_d\delta_{y_0}+r_\delta dS_0],\\
 \mu_a^r&=(\Psi_{a_H})_\#\mu_0^r-a_Hv_{a_H}\,dS_{a_H},\\
 H_a&=K_+\mu_a^r,\qquad R_a=H_a+\Delta_a,\\
 \Delta_a&=s^2A_{\rm gap}+Q_{\rm src}+E_{\rm phys}
       +(K_0-K_{a_H})\mu_0^r
       +a_HV_{a_H}-\int_0^{a_H}V_u\,du .
 \end{split}                                                     \tag{26}
\]
In the transported-kernel term only, \(K_u(y)=q_u(\Psi_uy)\operatorname{Obs}P_{B_u,\Psi_uy}\) acts on measures on \(\Sigma_0\). In \(H_a\), \(K_+\) acts directly on the physical \(\Sigma_+\). This distinguishes pullback from actual area and avoids a duplicate Jacobian. The resulting certificate is exactly
\[
 \boxed{\quad \|P_tR_a\|_X
       \le\|\mu_a^r\|_{\rm TV}\Omega_+(t)+\|P_t\Delta_a\|_X.\quad} \tag{27}
\]
To make every signed term explicit, retain
\[
 \begin{split}
 A_{\rm gap}&=L+\delta[J_dK_0(y_0)+r_\delta\operatorname{Obs}E_{B_0}q_0],\\
 Q_{\rm src}&=\operatorname{Obs}(E_{C_\delta}g_\delta-H_nc_n)-s^2L,\\
 E_{\rm phys}&=-\operatorname{Obs}\big[(v_h^{\rm bg}-U_{C_\delta})
                +(\widehat H_h-H_n)c_h+H_n(c_h-c_n)\big],\\
 c_h-c_n&=\widehat M_h^{-1}
       [(\widehat b_h-b_n)+ik(\widehat G_h-G_n)c_n],\\
 \widehat M_h&=A_n-ik\widehat G_h,\quad
 \widehat G_h=(\widehat H_h^\infty)^*\widehat H_h^\infty,\quad
 \widehat b_h=4\pi\widehat H_h^\infty(-d).
 \end{split}                                                     \tag{28}
\]
All three columns, cross-Gram entries, original load, complementary field and physical root coefficients are present. The infinity superscript in (28) is the ordinary far field, FF4 divided by \(4\pi\). One may bound \(\|\Delta_a\|\) by the corresponding sum of norms, but that sum is an upper estimate for a signed field; it is not a positive residual floor.

The elementary mass bound is
\[
 \|\mu_a^r\|_{\rm TV}\le
 m_0+a_H\!\int_{\Sigma_+}|v_{a_H}|dS,
 \quad m_0=s^2\delta[J_d+|r_\delta|\operatorname{area}(\Sigma_0)].   \tag{29}
\]
PriceR2 gives its more explicit comparison \(m_a\le M_1e_a\), with
\(M_1=(64/47)[M_0+t_0A_f/v_0]\) and
\(M_0=\delta[J_d+|r_\delta|\operatorname{area}(\Sigma_0)]/[(1-\eta/16)\ell]\).
That source reduction and its full signed comparison remain separate from native34's accepted scope. The new actuator argument can consume a verified version of that mass bound, but does not certify the residual discrepancy by consuming the measure.

In particular, an independently established bound
\(\|P_t\Delta_a\|\le C_\Delta e_a t^\beta+C_0e_a^2\), together with a paid \(m_a\le M_1e_a\), would turn (27) into a complete-residual certificate with any exponent below \(\min(\alpha,\beta)\). Neither that signed estimate nor its constants are supplied by this report. If an optical field is subtracted, its exact observation is subtracted from \(\Delta_a\); recovering the original residual retains that field's own contribution.

**Exact scope of the remaining payment.** For this single actual polynomial wall, (6)–(12) and (17)–(21) provide a quantitative route to the requisite all-order kernel and ambient bounds; no analytic-strip norm of the unknown residual is assumed. If one works only with the already printed finite \(H^4\) estimates and declines this new factorial/extension argument, the missing inputs are precisely (4) and the common amplitude/coordinate pairs used in (20), not “a power rate is impossible.” For a general later smooth state, those fixed positive-width inputs and their uniform constants must genuinely be re-established. For the actual complete frozen residual, the outstanding payment is the signed term in (27), even after the measure-to-actuator conversion succeeds. Actual signed-current price, augmented Runge, phase-profile occupancy, nonlinear feasibility, future regularity renewal and deep moving continuation are different obligations.

The complete invocation ledger is [GEVREY_EXPONENTIAL_READBACK/READ_SCOPE.md](../../subagents/sub69/GEVREY_EXPONENTIAL_READBACK/READ_SCOPE.md), with [SOURCES.sha256](../../subagents/sub69/GEVREY_EXPONENTIAL_READBACK/SOURCES.sha256) and [DELIVERABLES.sha256](../../subagents/sub69/GEVREY_EXPONENTIAL_READBACK/DELIVERABLES.sha256). Earlier outputs and primary ledgers are preserved. No actor, Goal call, fact submission, credential access, private worker-memory access, mathematical machine computation or outward publication was used.
