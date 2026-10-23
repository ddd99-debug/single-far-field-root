# Strong outer phase at the actual analytic first output

ADVICE_ONLY / UNVERIFIED. Same native home sub73, 2026-10-23. This completes the exceptional-first-symbol question in the previous [outer actuator report](OUTER_PHASE_ACTUATOR_ADVICE.md). The construction, physical state and incident field are unchanged. No native acceptance or general outer/two-wall impossibility is claimed. Complete direct reading and documentary bindings are in [the accompanying ledger](STRONG_OUTER_PHASE_COUNTER_READ_LEDGER.md).

**Result.** The exceptional branch is absent for every nontrivial fixed admissible noncolliding carrier on this particular frozen output. For each integer \(s\ge4\), let
\[
 \mathcal E_s=\sum_\ell\int_\Sigma
 C^2a_\ell^2|\nabla\phi_\ell|^{2s}\,dS,
 \qquad C=\Phi-2\Pi\varrho.
\]
Then \(\mathcal E_s>0\). For the complete compensated graph, along the already specified sequence \(\epsilon_N=w_N>0\), \(t_N=\sqrt{Nw_N}\), the actual pulled centered phase satisfies
\[
 \frac{\|\widetilde\Psi(f_N)-\Psi\|_{H^{s-1}(\Sigma)}}
 {|t_N|N^s}\longrightarrow\sqrt{\mathcal E_s/2},
 \qquad
 \frac{\|\widetilde\Psi(f_N)-\Psi\|_{H^{s-1}}}{\epsilon_N}
 \sim\sqrt{\mathcal E_s/2}\,\frac{N^{s+1}}{|t_N|}
 \longrightarrow\infty.                                      \tag{1}
\]
Here \(w_N\) is the full master-X norm of the actual outer first field derivative. All mixed terms, moving normals, physical areas, optical centering and nonlinear remainders are included below. The result also tolerates an additional fixed ordinary outer height of size \(\epsilon_N\). It concerns the phase **increment**, without subtracting its first jet or filtering it. The unnormalized increment tends to zero; it is its proposed remote-field normalization that fails.

## 1. Exact frozen state and why the analytic inference applies

Use precisely \((D,B)=(D_*,B^+)\) from native ac6edaca56e3ddfa, with its already selected finite design, strictly positive aperture scale, routes, six roots, all three source coefficients and original coefficient-one plane wave. The literal outer boundary is
\[
 Y_+(\theta,\phi)=Y_0(\theta,\phi)+a_H f(\theta,\phi)\nu_0(\theta,\phi),
\]
where \(f\) is the once-selected finite real trigonometric polynomial. The torus map and normal are analytic, and the accepted embedding margins give an analytic embedded connected compact surface \(\Sigma=\partial B\). The ambient cutoff is identically one at the wall. Its smoothness away from the wall does not change this conclusion. No analyticity of the entire future smooth eligibility class is asserted.

Write \(\nu\) for the material-outward normal, \(H=\operatorname{div}_\Sigma\nu\), \(S=d\nu\), and
\[
 q=\partial_\nu U_B,\quad T=U_D|_\Sigma,\quad
 c=\partial_\nu U_D|_\Sigma=q+\Lambda T,
 \quad \Lambda=\partial_\nu E_B.
\]
The complete outgoing solver \(E_B\), its entire DtN, and the original physical load are retained. The identity for \(c\) follows by solving \(U_D-U_B\) in the complete exterior of \(B\). There is a positive two-sided neighborhood of \(\Sigma\) in \(G_D\), so \(T,c\) are analytic there by interior elliptic analyticity, even though the inner wall need only be smooth.

For \(q\), analytic boundary regularity applies to the actual homogeneous Dirichlet Helmholtz solution on each analytic wall chart. After analytic flattening, the operator has analytic elliptic coefficients and the zero Dirichlet condition is complementing; the local Dirichlet estimate supplies admissibility. The \(M_j=j!\) case of Murthy's theorem gives analytic boundary jets. This is a local statement and uses no nonresonance of a bounded physical shell. The theorem's definitions, admissibility and statement were checked at printed pp. 356, 359–360; no full-paper proof reading is claimed. [Murthy, 1961](https://www.numdam.org/item/ASNSP_1961_3_15_4_355_0.pdf).

Keep the exact master observer
\[
 X=H^2(\{50/k<|x|<52/k\};\mathbb C)\oplus H^2(\mathbb S^2;\mathbb C),
 \quad R=\operatorname{Obs}(U_B-U_D),\quad e=\|R\|_X>0,
\]
with all Cartesian multiindices once and the full complex FF4 component. Set
\[
 \gamma=\frac{k}{16\pi^2},\quad \Pi=\gamma\|F_R\|_2^2>0,
 \quad m=\int_\Sigma|q|^2dS>0,\quad
 \varrho=|q|^2/m,\quad \Phi=\operatorname{Im}(\bar qT),
 \quad\Psi=\Phi-\Pi\varrho.                                  \tag{2}
\]
Positivity of \(\Pi\) follows from the nonzero outgoing residual and Rellich uniqueness; \(m>0\) follows from boundary Cauchy uniqueness for the actual nonzero incident problem.

For completeness, the optical sign is fixed without selecting any new finite optical test. The current of \(U_D\) is divergence free in the shell between the complete inner and outer walls and has zero flux on the Dirichlet inner wall. Therefore
\[
 0=\int_\Sigma\operatorname{Im}(\bar T c)dS
   =-\int_\Sigma\Phi\,dS+
                       \int_\Sigma\operatorname{Im}(\bar T\Lambda T)dS.
\]
The last integral is the outgoing flux of \(E_BT=-(U_B-U_D)\), equal to \(\gamma\|F_R\|_2^2\) under FF4. Hence
\[
 \int_\Sigma\Phi\,dS=\Pi,\qquad
 \int_\Sigma C\,dS=\Pi-2\Pi=-\Pi<0.                         \tag{3}
\]
All of \(q,T,\Phi,\varrho,C\) are real analytic on the connected analytic surface. Equation (3) excludes \(C\equiv0\); the analytic identity principle excludes an open zero patch. This does **not** give a pointwise positive lower bound for \(|C|\), a sign for \(C\) everywhere, or a uniform quantitative lower bound on a chosen tiny carrier patch.

## 2. The complete first derivative and its exact Sobolev energy

Fix once a finite real collection
\[
 h_N=\sum_{\ell=1}^M a_\ell\cos(N\phi_\ell),\qquad N\ge1.       \tag{4}
\]
The smooth amplitudes have compact support in a fixed neighborhood where \(|q|\ge q_*>0\). At least one amplitude is nonzero. On their supports \(|\nabla\phi_\ell|\ge\kappa>0\); on overlapping supports, \(|\nabla(\phi_\ell\pm\phi_j)|\ge\kappa>0\) for \(\ell\ne j\). All data and separation constants are independent of \(N\). Local charts and their physical metric/area are fixed. These are exactly the admissible carriers of the previous compensated construction. A carrier crossing zeros of \(q\) without a smooth compensator is outside that construction, not an exceptional case proved realizable here.

For a real height \(b\), denote the actual phase density pulled back by \(Y_b(y)=y+b(y)\nu(y)\), **including physical area**, by
\[
 \mathcal P(b)=\widetilde\Psi(b)
  =j_b\left[\operatorname{Im}(\overline{q_b}U_D)
                 -\Pi_b|q_b|^2/m_b\right]\circ Y_b.
\]
Here \(m_b=\int_{\Sigma_b}|q_b|^2dS_b\), \(\Pi_b=\gamma\|F_{U_{B_b}-U_D}\|_2^2\), and \(j_b=Y_b^*dS_b/dS\). All are the new actual objects. Put \(\mathscr A=D\mathcal P(0)\). Its full formula is
\[
 \begin{split}
 \Phi'[b]&=b\operatorname{Im}(\bar q c)
                   -\operatorname{Im}\{T\overline{\Lambda(qb)}\},\\
 \mu'[b]&=-2\operatorname{Re}(\bar q\Lambda(qb))-Hb|q|^2,\\
 m'[b]&=\int_\Sigma\mu'[b]dS,\qquad
 \varrho'[b]=(\mu'[b]-\varrho m'[b])/m,\\
 \Pi'[b]&=2\gamma\operatorname{Re}\langle F_R,W_{b,\infty}\rangle,
       \qquad W_b=-E_B(qb),\\
 \mathscr A b&=\Phi'[b]-\varrho\Pi'[b]-\Pi\varrho'[b].
 \end{split}                                                  \tag{5}
\]
In particular \(\Pi'[b]=\int\Phi'[b]\), not a discarded scalar. The normal/area calculation behind (5) is \(j'[b]=Hb\), \((q_b\circ Y_b)'=-\Lambda(qb)-Hbq\), and \(((q_b\circ Y_b)j_b)'=-\Lambda(qb)\).

The full outgoing DtN has real principal symbol \(-|\xi|_g\). Its radiation part and all lower symbols remain in (5). Its application in the first line contributes \(\Phi|\xi|_g\); the normalized positive density contributes \(2\varrho|\xi|_g\). The integral terms are finite-rank smoothing operators because their transpose coefficients are smooth. Thus
\[
 \sigma_1(\mathscr A)(y,\xi)=C(y)|\xi|_g.                      \tag{6}
\]

Use precisely the declared spectral norm
\[
 Z_s=H^{s-1}(\Sigma;\mathbb R),\qquad
 \|v\|_{Z_s}^2=(v,(1-\Delta_\Sigma)^{s-1}v)_{L^2(dS)},
 \quad s\in\mathbb Z,\ s\ge4.                                \tag{7}
\]
To avoid changing that norm to a convenient coordinate sum, apply the fixed pseudodifferential calculus directly to
\(\mathscr A^*(1-\Delta_\Sigma)^{s-1}\mathscr A\). Its order is \(2s\) and its principal symbol is \(C^2|\xi|_g^{2s}\). On each fixed oscillatory amplitude its leading term is \(N^{2s}C^2a_\ell|\nabla\phi_\ell|^{2s}\cos(N\phi_\ell)\), with an \(L^2\) error bounded by a fixed constant times \(N^{2s-1}\). The diagonal \(\cos^2\) contributes one half. Integrating the \(2\phi_\ell\) and every \(\phi_\ell\pm\phi_j\) term by parts gives the remaining lower-order error. Consequently a finite fixed \(D_s\) satisfies
\[
 \left|N^{-2s}\|\mathscr A h_N\|_{Z_s}^2
                              -\frac12\mathcal E_s\right|
       \le \frac{D_s}{N}.                                    \tag{8}
\]
The constant contains finite amplitude/phase/symbol/metric/cutoff seminorms and inverse nonstationarity bounds, including all centering and outgoing terms. These are finite fixed-data costs, not an estimate uniform on a merely bounded \(H^s\) family. The fixed local DtN calculus used here is the previously read native mechanism; no inner circulation construction is repeated.

If \(a_\ell\not\equiv0\), its nonzero set contains an open patch. That patch cannot be contained in the zero set of \(C\), by §1. On a smaller open patch all three factors \(C^2,a_\ell^2,|\nabla\phi_\ell|^{2s}\) are positive. Thus \(\mathcal E_s>0\) for **each** fixed nontrivial collection. Define
\[
 \ell_s=\tfrac12\sqrt{\mathcal E_s}>0,\qquad
 N_s\ge\max\{N_{\rm calculus},4D_s/\mathcal E_s,1\}.
\]
Then, for every \(N\ge N_s\),
\[
 \|\mathscr A h_N\|_{Z_s}\ge\ell_s N^s.                       \tag{9}
\]
This removes the old exceptional branch. The carrier-dependent price \(D_s/\mathcal E_s\) is retained. Analyticity alone does not bound it uniformly over shrinking supports, rescaled amplitudes, changing phases or future walls.

## 3. Full compensated second jet, transport and centering

Define the complete real compensator
\[
 g_N=Hh_N^2+2h_N\operatorname{Re}\frac{\Lambda(qh_N)}q,
 \qquad f_{N,t}=t h_N+\tfrac12t^2g_N.                         \tag{10}
\]
Products use the total sum \(h_N\); none of its cross terms is dropped. All supported quotients extend smoothly by zero. With \(A_qh=\operatorname{Im}(\bar q\Lambda(qh))\), the Eulerian field derivatives are
\[
 W_N=-E_B(qh_N),\qquad Z_N=E_Bd_N,\qquad
 d_N=2h_N\Lambda(qh_N)+Hh_N^2q-g_Nq
                  =2i h_N A_qh_N/\bar q.                    \tag{11}
\]
They are outgoing solutions on the complete own exterior. Cancellation in the last expression is only a cancellation of the real quadratic Dirichlet datum.

Here are the entire density jets whose costs will be bounded, with \(h=h_N,g=g_N,d=d_N\). Set \(\mathfrak q_t=(q_t\circ Y_t)j_t\), \(\mu_t=|\mathfrak q_t|^2/j_t\), and \(T_t=U_D\circ Y_t\). Direct differentiation gives
\[
 \begin{split}
 j'&=Hh,\qquad j''=Hg+(H^2-|S|^2)h^2+|\nabla h|^2,\\
 \mathfrak q'&=-\Lambda(qh),\qquad
 \mathfrak q''=\Lambda d+(\Delta_\Sigma+k^2)(h^2q),\\
 T'&=hc,\qquad T''=gc-h^2(Hc+\Delta_\Sigma T+k^2T),\\
 \widetilde\Phi''&=\operatorname{Im}\left\{
 T\overline{\Lambda d}+T\Delta_\Sigma(h^2\bar q)
       -h^2\bar q\Delta_\Sigma T+2i h c A_qh/q\right\}.
 \end{split}                                                  \tag{12}
\]
The tangential divergence in the last line is retained pointwise. For a check on the second conormal formula, expand the area-normal vector as
\(\det(I+fS)[\nu-(I+fS)^{-1}\nabla f]\), differentiate the full gradient at \(y+f\nu\), and use \(\partial_{\nu\nu}U_B=-Hq\). The tangential terms sum to \(\Delta_\Sigma(h^2q)\); suppressing either the normal tilt or area would give a different jet.

The complete normalization derivatives are
\[
 \begin{split}
 \mu'&=2\operatorname{Re}(\bar q\mathfrak q')-j'|q|^2,\\
 \mu''&=2\operatorname{Re}(\bar q\mathfrak q'')+2|\mathfrak q'|^2
       -4j'\operatorname{Re}(\bar q\mathfrak q')
                         +(2(j')^2-j'')|q|^2,\\
 m'&=\int\mu',\quad m''=\int\mu'',\quad
 \widetilde\varrho'=(\mu'-\varrho m')/m,\\
 \widetilde\varrho''&=(\mu''-\varrho m'')/m
                            -2(m'/m)\widetilde\varrho',\\
 \Pi''&=2\gamma\{\|W_{N,\infty}\|_2^2
                   +\operatorname{Re}\langle F_R,Z_{N,\infty}\rangle\},\\
 \widetilde\Psi''&=\widetilde\Phi''-\Pi''\varrho
                    -2\Pi'\widetilde\varrho'-\Pi\widetilde\varrho''.
 \end{split}                                                  \tag{13}
\]
Integrals have physical area. Equations (12)–(13), including the radiative term \(\|W_{N,\infty}\|_2^2\), agree with \(\int\widetilde\Psi''=0\). The proof of (1) does not replace these jets by their weak average, nor require a proper local-support complement. Its first-symbol estimate applies also to a finite cover of admissible carrier patches.

## 4. Finite forward constants and every mixed remainder

Fix \(s\), and put \(p=s+8\). A small fixed \(C^p\) height ball of radius \(r_s>0\) gives a three-times differentiable map \(\mathcal P:C^p\to Z_s\). The following describes the construction and dependencies of its bounds; these are forward costs, not a hypothesized phase inverse.

Extend a height with the fixed collar cutoff, identity outside \(44/k\). On \(B_{45/k}\setminus\overline B\), the full weak operator has coefficients \(\det F F^{-1}F^{-T}\), \(\det F\), the full sphere outgoing DtN, and fixed original load \(\ell_p\). Write \(M_B\) for the frozen weak inverse norm. Bound the first three matrix derivatives of these rational coefficient maps on \(\|F-I\|\le1/4\); include the collar extension and its spatial derivatives. Their weak-operator bounds are finite numbers \(a_i\), \(i=1,2,3\). Taking \(M_B a_1 r_s\le1/2\) bounds the inverse by \(2M_B\).

For unit height directions, the solution-derivative bounds in \(H^1\) can be generated by
\[
 U_0=2M_B\|\ell_p\|,\qquad
 U_j=2M_B\sum_{i=1}^j\binom ji a_iU_{j-i},\quad 1\le j\le3.   \tag{14}
\]
The mixed-direction version follows from the corresponding subset sum in the differentiated equation. Fixed-collar elliptic estimates upgrade these bounds to the required finite spatial orders: at each order retain the differentiated coefficient terms and the already bounded lower-order solution terms. The extra eight derivatives in \(p\) leave a margin for conormal trace, multiplication and Sobolev embedding on the two-dimensional wall. This uses the same complete inverse/regularity construction in native 9c and ac6, with one additional coefficient derivative, not a truncated exterior problem.

Now apply finite product/quotient differentiation to \(q_b,j_b,T_b\), the complete sphere-to-X/FF4 map, and \(m_b^{-1}\). Source evaluation costs the actual \(U_D\) derivatives on a fixed two-sided collar disjoint from \(D\); all original positive-scale source/inverse dependence stays in those finite constants. A preliminary forward Lipschitz bound for \(m_b\) permits a further shrink so \(m_b\ge m/2\). This produces explicit finite product-sum constants \(K_{1,s},K_{2,s},K_{3,s}\) bounding the first three derivatives of \(\mathcal P\) on the height ball. They depend on \(M_B,\ell_p\), the collar elliptic constants, coefficient derivatives, metric/area and inverse-chart bounds, \(U_D\)'s collar derivatives, and powers of \(m^{-1}\). No smallness or uniformity in the frozen aperture scale is asserted. None of these constants is defined as a desired residual divided by an unknown control.

One explicit final assembly is useful. Put \(r=s-1\), and let \(A_s\ge1\) be the fixed \(H^r\) algebra constant. For unit \(C^p\) directions, let \(b_j,t_j,v_j\) be the forward bounds just constructed for derivatives of \(\mathfrak q_b,T_b,j_b^{-1}\) in \(H^r\), and let \(f_j\) bound derivatives of the complete residual FF4 in \(L^2\), for \(0\le j\le3\). These include the zeroth-order bounds on the entire small ball. Define
\[
 \begin{split}
 u_j&=A_s^2\sum_{i+l+a=j}\frac{j!}{i!l!a!}\,b_i b_l v_a,
 &\pi_j&=\gamma\sum_{i=0}^j\binom ji f_i f_{j-i},\\
 M_j&=|\Sigma|^{1/2}u_j\quad(j\ge1),
 &z_0&=2/m,\quad z_j=(2/m)\sum_{i=1}^j\binom ji M_i z_{j-i}.
 \end{split}
\]
Here \(u_j\) bounds the positive density derivatives and \(z_j\) bounds derivatives of \(m_b^{-1}\); the latter recursion is simply the differentiated equation \(m_bm_b^{-1}=1\). A valid bound for each \(1\le j\le3\) is
\[
 K_{j,s}=A_s\sum_{i=0}^j\binom ji b_i t_{j-i}
           +\sum_{i+l+a=j}\frac{j!}{i!l!a!}\,\pi_i u_l z_a.   \tag{14a}
\]
Thus the optical and global-denominator costs in the Taylor constants are explicitly retained, in addition to the full inverse and geometric costs generating their component bounds.

The conservative carrier bounds are
\[
 \|h_N\|_{C^j}\le H_jN^j,\qquad
 \|g_N\|_{C^j}\le G_jN^{j+3}.                                \tag{15}
\]
For the second inequality, use the full \(\Lambda:H^{j+3}\to H^{j+2}\hookrightarrow C^j\) bound, the fixed derivatives of \(q,1/q,H\), and the product rule at each derivative split. This deliberately retains the existing conservative loss; no sharper compensator estimate from another lane is imported.

One may add a fixed real smooth ordinary profile \(v\) at size \(\epsilon=t^2/N\). Replace \(g_N\) by \(\widehat g_N=g_N+2v/N\) and \(G_j\) by a larger finite constant. Thus
\[
 f=t h_N+\tfrac12t^2\widehat g_N
   =t h_N+\tfrac12t^2g_N+\epsilon v.                           \tag{16}
\]
The complete quadratic phase coefficient is
\[
 \mathcal B_N=\mathscr A\widehat g_N
                        +D^2\mathcal P(0)[h_N,h_N],
 \qquad \|\mathcal B_N\|_{Z_s}\le Q_sN^{2p},                  \tag{17}
\]
where \(Q_s=K_{1,s}G_p+K_{2,s}H_p^2\) suffices since \(p\ge3\). For \(v=0\) this is exactly (12)–(13). The additional term is \(2\mathscr Av/N\); none of the higher mixed terms is removed.

Taylor expansion in the **total graph height** gives
\[
 \mathcal P(f)-\mathcal P(0)=t\mathscr A h_N
                    +\tfrac12t^2\mathcal B_N+\mathcal R_{N,t},
\]
\[
 \begin{split}
 \|\mathcal R_{N,t}\|_{Z_s}\le{}&
 \tfrac12K_{2,s}|t|^3H_pG_pN^{2p+3}
 +\tfrac18K_{2,s}t^4G_p^2N^{2p+6}\\
 &+\tfrac16K_{3,s}
       (|t|H_pN^p+\tfrac12t^2G_pN^{p+3})^3.                  \tag{18}
 \end{split}
\]
The first two terms are the exact \(h/\widehat g\) and \(\widehat g/\widehat g\) Hessian terms; the last is the complete third-order remainder. They include ordinary/carrier/compensator interactions, all transport, \(m_b^{-1}\), \(\Pi_b\) and the full physical forward solution. If \(|t|N^3\le1\), (18) is at most
\[
 R_s|t|^3N^{3p},\quad
 R_s=\tfrac12K_{2,s}H_pG_p+\tfrac18K_{2,s}G_p^2
                      +\tfrac16K_{3,s}(H_p+G_p/2)^3.          \tag{19}
\]
This is a fixed finite-order estimate, not a uniform all-order Taylor bound.

## 5. Finite-frequency certificate and the existing field sequence

For \(N\ge N_s\), let \(D_p=H_p+G_p/2\). The following are simultaneous finite, sufficient conditions:
\[
 \begin{split}
 0<|t|&\le N^{-3},\qquad D_p|t|N^p\le r_s,\\
 \tfrac12Q_s|t|N^{2p-s}&\le\ell_s/4,\qquad
 R_st^2N^{3p-s}\le\ell_s/4.                                \tag{20}
 \end{split}
\]
For example, the minimum of
\[
 N^{-3},\quad\frac{r_s}{D_pN^p},\quad
 \frac{\ell_s}{2\max\{1,Q_s\}}N^{s-2p},\quad
 \sqrt{\frac{\ell_s}{4\max\{1,R_s\}}}\,N^{(s-3p)/2}          \tag{21}
\]
is a positive allowed upper bound. Under (20), the reverse triangle inequality, (9) and (17)–(19) yield the actual lower bound
\[
 \|\widetilde\Psi(f)-\Psi\|_{Z_s}
       \ge\tfrac12\ell_s|t|N^s,
 \qquad
 \frac{\|\widetilde\Psi(f)-\Psi\|_{Z_s}}{\epsilon}
       \ge\tfrac12\ell_s\frac{N^{s+1}}{|t|},\quad
 \epsilon=t^2/N.                                            \tag{22}
\]
This is a lower bound for the full increment, not a conclusion inferred from a growing upper bound. More precisely,
\[
 \left\|\frac{\widetilde\Psi(f)-\Psi}{tN^s}
                  -\frac{\mathscr A h_N}{N^s}\right\|_{Z_s}
 \le\tfrac12Q_s|t|N^{2p-s}+R_st^2N^{3p-s}.                   \tag{23}
\]

The remote-field construction remains at its prior exact scope. Its smooth separated Poisson/FF4 kernels imply
\[
 w_N=\|\operatorname{Obs}W_N\|_X>0,\qquad
 w_N\le C_LN^{-L}\quad\hbox{for every fixed }L.               \tag{24}
\]
Strict positivity for all sufficiently large \(N\) follows from noncolliding energy, \(qh_N\not\equiv0\), and outgoing injectivity. Set \(\epsilon_N=w_N\), \(t_N=\sqrt{Nw_N}\). Then \(t_N\) decays faster than every fixed inverse power. All inequalities (20), at every separately fixed order, hold eventually. Equations (8) and (23) prove (1).

The prior full-X direction is
\[
 \mathcal W_r=\tfrac i4\operatorname{Obs}E_B[r/\bar q],\qquad
 r=\operatorname{div}(\mathsf KJ_q),\quad J_q=\operatorname{Im}(\bar q\nabla q),
 \quad \mathsf K=\sum_\ell\frac{a_\ell^2}{|\nabla\phi_\ell|}
                           (I-e_\ell\otimes e_\ell).
\]
For (16), the normalized field tends to \(\mathcal W_r-\operatorname{Obs}E_B(qv)\); its sufficient finite error remains of the form
\[
 C_X/N+Nw_N/|t|+C_X|t|N^6,                                  \tag{25}
\]
after recording the fixed \(v\) costs. This reuses the earlier outer calculation; the inner N37 construction is not rerun. In particular (1) remains true even if this field direction is zero. It is a failure of identifying a small remote field with a comparably normalized strong wall phase.

Parameter order is essential. First freeze the actual state, then choose \(s\), the fixed carriers, all constants and tolerances. Next choose a **finite** \(N\ge N_s\). Choose a positive \(t\) satisfying (20) and any field tests (25), and set \(\epsilon=t^2/N\). For a field tolerance \(\eta\), the first-jet test requires \(|t|\ge Nw_N/\eta\), as well as the upper bounds. Superalgebraic (24) makes that finite intersection nonempty for large enough \(N\); the stated sequence is one explicit selector. At a prescribed \(\epsilon\), substitute \(t=\sqrt{\epsilon N}\) into all tests. Neither \(\epsilon=e\) nor \(\epsilon=e^2\) may be held fixed while sending \(N\) indefinitely beyond the legal window. The frozen design/aperture/source is never reselected to justify a limit.

## 6. Actual Sobolev and geometry costs

The comparison in (1) and (22) uses the actual density convention of the phase problem and its exact spectral \(Z_s\) norm. It also has an equivalent intrinsic moving-wall interpretation: subtract from the new phase the pushforward of the old density,
\[
 \Psi_{B_f}-(\Psi/j_f)\circ Y_f^{-1}.
\]
Pullback multiplied by \(j_f\) gives exactly \(\widetilde\Psi(f)-\Psi\). On the small \(C^p\) graph ball, composition, multiplication by \(j_f\), and the metric change give uniformly equivalent intrinsic \(H^{s-1}(\Sigma_f)\) and reference norms. This follows from the integer spectral energy, the finite product rule, and the inverse-chart bounds through finitely many orders; \(p=s+8\) is more than needed. Along the sequence these norm-equivalence factors tend to one. There is no hidden weak trace, homogeneous replacement norm, low-frequency projection or subtracted linear jet.

For each fixed integer \(j\ge0\), the actual height obeys
\[
 \|f\|_{C^j}\le H_j|t|N^j+\tfrac12G_jt^2N^{j+3}
             =H_j\sqrt\epsilon N^{j+1/2}
                       +\tfrac12G_j\epsilon N^{j+4}.          \tag{26}
\]
There is also a true lower cost. Noncollision gives
\[
 N^{-2j}\|h_N\|_{H^j}^2\longrightarrow
       \tfrac12\sum_\ell\int a_\ell^2|\nabla\phi_\ell|^{2j}dS>0.
\]
The \(H^j\) compensator cost is at most a fixed constant times \(N^{j+3}\). Thus, under an additional explicit small upper bound on \(|t|N^3\) depending on these two fixed constants, it cannot cancel the height's leading \(H^j\) norm. Since \(C^j\) controls \(H^j\) on this compact surface,
\[
 \|f\|_{C^j}\ge c_j|t|N^j,\qquad
 \frac{\|f\|_{C^j}}\epsilon\ge c_jN^{j+1}/|t|.               \tag{27}
\]
These conditions hold eventually along (24). The corresponding Sobolev control price \(\|f\|_{H^s}/\epsilon\) also diverges. Small absolute geometry is entirely consistent with this large price per unit remote-field response.

| Paid object | Dependence and finite condition |
|---|---|
| Complete path | Use \(f_\tau=\tau t h_N+\tau^2t^2\widehat g_N/2\), \(0\le\tau\le1\); its path length at order \(j\) is bounded by a fixed constant times the two terms in (26). Straight interpolation does not inherit the compensated jets. |
| Ambient map and inverse | Fixed collar-extension constants times \(\|f\|_{C^j}\), with \(\|D H_f\|<1/4\); differentiate the inverse-map equation for higher costs. |
| Topology, gap and reach | Retain the original positive D–B gap, observation/support clearances, local singular-value margin and separated-pair chord margin; impose the associated \(C^0,C^1,C^2\) smallness in \(r_s\). The complete CB material, boundary and own exterior are transported by a diffeomorphism. D and its channels stay fixed. |
| Normal, area and regraph | Full \(F^{-T}\nu/|F^{-T}\nu|\) and \(\det F\,|F^{-T}\nu|\), with the required extra height derivatives and inverse-chart constants. No free coordinate reset. |
| Complete field and conormal | Full inverse, unchanged original load, all sphere modes, collar elliptic constants and (14). No inner resonance or exterior radiation term is suppressed. |
| Phase | Exact (5), (12)–(13), \(m_b\ge m/2\), the spectral energy \(\mathcal E_s\), and every term in (18). |
| Uniformity | Constants depend on this positive-scale state and this fixed collection. They have not been numerically evaluated; no uniform lower \(\mathcal E_s\), useful-amplitude payment, common infinite-order ball or renewable trajectory is supplied. |

The conclusion strengthens only the earlier construction-specific diagnosis: analyticity removes its first-symbol exception, and the full nonlinear strong phase has the sharp leading normalization (1) with paid finite costs. It does not rule out a differently designed compensation, frequency-dependent carriers, another amplitude regime outside (20), an actual target-specific finite update, inner motion or the complete two-wall problem. It supplies no new initial H construction and no finite optical-mean selection result. All conclusions here remain advisory until rebuilt and accepted through the project's normal proof process; this helper creates no gate or successor.
