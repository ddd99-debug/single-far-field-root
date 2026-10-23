ADVICE_ONLY — same nativehome sub82 — 2026-10-23 UTC.

For the complete fixed-reference ambient map, the answer is **yes**: the weak form, transported moments, complete complement and Schur matrix, original-plane load, implicit six-root map and separated physical observer have third-jet bounds in the ambient C1 norm. The sufficient normalized cubic price is then **sqrt(epsilon) N^(9/2)**. There is no necessary second spatial derivative in that operator argument.

There is a precise qualification about the physical control chart. A jointly affine fixed-reference chart has the required property. So does applying the original smooth finite-dimensional tuning map AFTER the graph, with the finite smooth-control constants paid below. An arbitrary composition order does not. The current Budget R4 proof says “composed in a declared order” without specifying that order globally. Consequently this is a proved C1 price mechanism and an explicit admissible realization of that chart, **not an unconditional upgrade of every implementation allowed by that wording**. Section 7 identifies the exact derivative loss for the opposite order. Budget R5 owns identifying/using its actual retuned family and its actual target range.

The core dependence on the total ambient displacement is holomorphic. The physical chart and the resulting root branch need only be C3; smooth compactly supported control fields do not, by themselves, make a composition chart analytic. No spatial analyticity of a merely C1 wall, boundary Cauchy estimate, cheap inverse, or h-uniform root constant is claimed. The geometry/reach and higher conormal costs remain separate.

This supplements [SHARP_PHASE_DTN_ADVICE.md](SHARP_PHASE_DTN_ADVICE.md), using its same frozen positive h, profiles, carriers and complete DtN estimate. Its 24-derivative root-averaging qualification is unchanged. Direct scopes and the corrected 27-versus-29 COMMON annotation are recorded in [RETUNED_C1_PRICE_READ_LEDGER.md](RETUNED_C1_PRICE_READ_LEDGER.md). No source status is promoted by this advice.

**1. The space and the exact pulled problem.**

Freeze the same complete smooth body D, enclosing sphere S at 45/k, finite design, positive h, original six controls and reference moments. Let Omega be the ENTIRE fluid inside S, including all cavities, channels and rounded junctions. Let V be H1(Omega) with zero material-wall trace, with its fixed norm. Extend a wall graph by a fixed bounded linear tubular extension E into
\[
 {\cal X}=\{w\in C^1(\mathbb R^3;\mathbb C^3):
                 \operatorname{supp}w\subset K\Subset B_{44/k}\}.
\]
The support K and all extension constants are fixed first. An ordinary profile may use the entire inner wall and its own fixed extension. The outer body has a separate copy of this construction. Norms for graph directions below include the actual extension constants.

For real w with ||Dw||_infinity<c<1, Phi_w=Id+w is an ambient diffeomorphism. Put T=I+Dw, J=det T and A=J T^-1 T^-T. With complex-bilinear duality the EXACT form is
\[
 B_w(u,z)=\int_\Omega(A\nabla u\cdot\nabla z-k^2Juz)
                  -\langle\Lambda_S\operatorname{Tr}u,\operatorname{Tr}z\rangle.
 \tag{1}
\]
Here Lambda_S is the entire outgoing sphere DtN, without harmonic truncation. The exact load is
\[
 \ell_p(z)=\langle\partial_rp-\Lambda_Sp,\operatorname{Tr}z\rangle,
       \qquad p(x)=e^{ikd\cdot x}.
 \tag{2}
\]
It is independent of w because Phi_w is identity near S. The total pulled field is u_w=B_w^-1 ell_p; its incident coefficient is exactly one.

The coefficient mapping w -> (A,J) is holomorphic from a complex C1 ball into L-infinity. Matrix inversion has the exact derivatives
\[
 D^r(T^{-1})[H_1,\ldots,H_r]
 =(-1)^r\sum_{\pi\in{\mathfrak S}_r}
 T^{-1}H_{\pi(1)}T^{-1}\cdots H_{\pi(r)}T^{-1}.
 \tag{3}
\]
Each H_i is D(delta w_i), never D2(delta w_i). Determinant differentiation and the product rule therefore give, for r=1,2,3,
\[
 \|D^r B_w[\delta w_1,\ldots,\delta w_r]\|_{V\to V^*}
       \le a_r\prod_i\|\delta w_i\|_{C^1}.
 \tag{4}
\]
The constants depend on c, k, the fixed reference norm and extension geometry. All volume coefficients are retained. A divergence-form STRONG equation would differentiate A in space and unnecessarily ask for D2w. It is not used here.

This argument extends the forward map to a C1 neighborhood for estimating it. The physical paths used below still have smooth walls. It does not declare arbitrary C1 walls eligible for the original C-infinity CB class.

**2. Complete inverse and original-plane third jet.**

Let K0 bound the actual complete inverse at the reference state. A sufficient local complex neighborhood is
\[
 K_0\|B_w-B_0\|<1/2,\qquad \|B_w^{-1}\|\le2K_0.
 \tag{5}
\]
This is a local existence argument, not a claim that Budget R4's larger real Gram neighborhood satisfies (5). Alternatively, on any certified real product/interpolation neighborhood with complete inverse cap K, differentiate the inverse there. Real radiative positivity need not, and must not, be extended to complex geometry.

If R=B^-1 and (4) holds on that neighborhood, direct differentiation gives
\[
\begin{aligned}
 \|DR\|&\le K^2a_1=:r_1,\\
 \|D^2R\|&\le2K^3a_1^2+K^2a_2=:r_2,\\
 \|D^3R\|&\le6K^4a_1^3+6K^3a_1a_2+K^2a_3=:r_3.
\end{aligned}                                                   \tag{6}
\]
The norms are multilinear C1 operator norms. Thus
||D^j u|| <= r_j ||ell_p|| into V for j=1,2,3. These caps cover arbitrary loads in the complete space before specializing to (2). The K powers can be enormous at fixed h; they are not replaced by an exposed-patch response constant.

The actual amplitude/frequency path and every interpolation used in its Taylor estimate must fit a common real neighborhood on which these caps hold. The statement “fixed h” makes local constants finite, not small or already affordable.

**3. Transported moments, all lifts and the full Schur/load system.**

Let ell_i be the three fixed reference moment functionals and W=intersection ker ell_i. In the actual family they are transported. For reference density sigma_i and a physical field U this means exactly
\[
 \sigma_{i,w}(\Phi_w(x))J_w(x)=\sigma_i(x),\qquad
 \int_{\Phi_w(\Omega)}\sigma_{i,w}U
       =\int_\Omega\sigma_i(U\circ\Phi_w).
 \tag{7}
\]
Thus W does not move in pulled coordinates. The pulled physical density sigma_i/J is analytic there. Differentiating a physical inverse map or a moving support indicator is unnecessary. Equation (7) retains the transport terms; it does not discard them. With a fixed physical smooth density instead, its pullback would be sigma_i(Phi_w)J_w, with C3 bounds involving the FIXED density's derivatives through three. That different convention must not be substituted for (7).

Assume the actual complete complement inverse Q0 exists, as in the current Budget R4 interface. On its paid neighborhood Q=(B_w|W)^-1 is analytic/C3 by the same inverse calculation. Fix moment-normalized baseline lifts w_0j. Then exactly
\[
 w_j=w_{0j}-Q\{(B_w-B_0)(w_{0j},\cdot)|_W\},\qquad
 Z_{ij}=B_w(w_i,w_j).
 \tag{8}
\]
These are C3 maps into V and Sym_3(C), with bounds in C1 directions. They use the COMPLETE complement; no cavity, tube or exterior mode is projected away.

Write
\[
 v=Q(\ell_p|_W),\quad \beta_j=\ell_p(w_j)=4\pi F_j(-d),
 \quad \alpha=Z^{-1}\beta,\quad u=v+w\alpha.
 \tag{9}
\]
The factor 4pi uses Budget R4's ordinary far-field columns; the physical observer below uses FF4. The opposite moment sources of v and w alpha cancel exactly. Every derivative of (9), including beta and v, is included in (6). In particular,
\[
 \dot\alpha=Z^{-1}\gamma,\qquad
 \gamma_j=-\dot B(u,w_j).
 \tag{10}
\]
Retuning does not set this three-complex-component vector to zero. The matrix inverse, all Gram cross terms, all three coefficients and the 33 entry stay in the map. For real geometry the exact identity is Z=Re Z-ik F^*F; this is not a positivity statement at complex parameters.

For arbitrary ordinary motion touching the moment supports, the material derivative is U'[f]+V_f dot grad U. Consequently the boundary expression for its modal numerator contains the existing transport term
\[
 \gamma_f=\int_\Gamma\kappa(-qf)\,dS
                    +Z_0\,\ell(V_f\cdot\nabla U).
 \tag{11}
\]
The weak derivative (10) automatically retains it. Only for the separated exposed motion is the second term absent. A C1 Taylor cap is not a source-moment cancellation.

**4. H2 annulus and full-sphere observations without moving-wall Cauchy bounds.**

For outgoing perturbations, let gamma be the Dirichlet trace on the fixed sphere S. The exterior solution is given by the complete Green representation with gamma and Lambda_S gamma. Trace H1 -> H^(1/2)(S), and Lambda_S:H^(1/2)->H^(-1/2), suffice. On 46/k<|x|<54/k, the Green kernels are separated from S. Their first two x derivatives, and the first two angular derivatives of the complete FF4 kernel, are smooth on the compact source sphere. Sobolev duality therefore gives the fixed bounded map
\[
 {\cal K}:H^{1/2}(S)\longrightarrow
       H^2(\{46/k<|x|<54/k\})\times H^2(\mathbb S^2).
 \tag{12}
\]
It uses every angular direction and the full sphere DtN. No source-wall normal trace estimate is used.

For the total field the observation is the affine map consisting of p on the annulus plus K(Tr u-Tr p), with the scattered FF4 component. Its derivatives are simply K Tr D^j u. The master X annulus 50/k<|x|<52/k is a restriction of this Yplus observation. The original plane cancels in the two-body residual, not in either original forward solve.

The same sphere operator observes lifts and the forced complement, because their transported moment supports are inside the fixed sphere. Hence it also bounds all load/receiver derivatives in (9); evaluation at -d is bounded on H2(S2), or one can use ell_p directly. On real parameters the complete Gram F^*F is C3 by the continuous full L2 pairing: its r-th derivative is the sum over all subsets I of the r directions of (D_I F)^* D_(I-complement) F. Every diagonal and cross term remains. This Gram is real analytic when the chart is real analytic, not holomorphic in complex parameters. There is no appeal to finite-C1 boundary regularity producing analytic continuation, high wall jets, a complex spatial collar, or boundary Cauchy estimates.

**5. The exact six-root third jet and its price.**

Write s for the complete non-tuning graph inputs, including any ordinary inner slot. Write z in R6 for changes of the ORIGINAL numerical controls. Let Psi(s,z) be their declared ambient chart. The chart condition needed here is
\[
 \|D^j\Psi(s,z)[(a_1,b_1),\ldots,(a_j,b_j)]\|_{C^1}
       \le c_j\prod_i(\|a_i\|_{C^1}+|b_i|),\quad 1\le j\le3.
 \tag{13}
\]
All c_j must be independent of N,epsilon after the body/control chart is fixed. Exact admissible choices and the failing composition are in section 7. Transport the moments through this SAME map.

With the fixed transmission scale tau=h^3 exp(-mu_ch/h), set
\[
 {\cal F}(s,z)=\operatorname{Re}Z(\Psi(s,z))-\tau^2 A_m,\qquad
 {\cal L}={\cal F}_z(0,0).
 \tag{14}
\]
All six symmetric entries occur. Use the SAME original root Jacobian, assumed invertible in the current interface. The real implicit function theorem supplies z=z(s), with z(0)=0, after paying the actual root/control ball and complement neighborhood. If (13) is C3, this branch is C3. If the whole chart is real analytic, it is real analytic; a holomorphic extension of the core form alone does not justify that extra assertion.

Here are the complete jets, which also give quantitative bounds. At any branch point put y_a=(a,z_a), and y_ab=(0,z_ab). Then
\[
\begin{aligned}
 z_a&=-{\cal F}_z^{-1}{\cal F}_s[a],\\
 z_{ab}&=-{\cal F}_z^{-1}D^2{\cal F}[y_a,y_b],\\
 z_{abc}&=-{\cal F}_z^{-1}\{D^3{\cal F}[y_a,y_b,y_c]
      +D^2{\cal F}[y_{ab},y_c]+D^2{\cal F}[y_{ac},y_b]
                                      +D^2{\cal F}[y_{bc},y_a]\}.
\end{aligned}                                                    \tag{15}
\]
The second line contains F_ss, BOTH mixed terms and F_zz. No term is dropped on support grounds.

For a uniform cap l on ||F_z^-1|| and caps m_j on ||D^j F|| in the product C1 norm, sufficient root caps are
\[
 p_1=l m_1,\quad p_2=l m_2(1+p_1)^2,\quad
 p_3=l\{m_3(1+p_1)^3+3m_2p_2(1+p_1)\}.                \tag{16}
\]
For example l=2||L^-1|| follows on the usual small root ball. The m_j include the full lifts, coefficient/control derivatives and moment convention. They can have very bad h/design dependence. No full inverse is needed to define Z, but the physical field still requires it.

Let O(s,z) be the full physical observation and let o_j bound its first three product derivatives, obtained from (4)-(13). Then O_rt(s)=O(s,z(s)) has
\[
\begin{aligned}
 B_{2,rt}&\le o_2(1+p_1)^2+o_1p_2,\\
 6B_{3,rt}&\le o_3(1+p_1)^3+3o_2(1+p_1)p_2+o_1p_3.
\end{aligned}                                                     \tag{17}
\]
Here B3,rt bounds the second-order Taylor remainder divided by ||s||_C1^3. Formula (17) includes every root/load/Schur/receiver term. Add the independent outer-map ordinary Hessian where needed. This is the missing C1 Taylor argument; merely citing the unretuned Hessian would not supply it.

**6. The unchanged target, including its ordinary retuning and neutral drift.**

Use the SAME normalized smooth profiles and full carrier list from the sharp advice:
\[
 \|h_N\|_{C^1}\le HN,\qquad \|g_N\|_{C^1}\le GN^2,\qquad
 t=\sqrt{\epsilon N},\qquad x=tN.
 \tag{18}
\]
H and G include their fixed C1 extension factors. The second inequality is the COMPLETE DtN estimate from the previous advice; it still needs profile derivatives through four. The g_N is fixed at the reference body, not recomputed at each moving point.

The path is
\[
 s(u)=ut h_N+u^2(t^2g_N/2-\epsilon\widehat f),\quad
 s_B(u)=-u^2\epsilon\widehat f_B,\qquad 0\le u\le1,
 \tag{19}
\]
with z=z(s(u)) throughout. All ordinary directions use their true complete-wall coefficient derivatives.

For A=t h_N, C=t^2g_N-2epsilon fhat, the actual knob and field jets are
\[
\begin{aligned}
 \eta&=-{\cal L}^{-1}\operatorname{Re}Z_s[A],\\
 \zeta&=-{\cal L}^{-1}\operatorname{Re}
       \{Z_s[C]+Z_{ss}[A,A]+2Z_{sz}[A,\eta]+Z_{zz}[\eta,\eta]\},\\
 O_1&=O_s[A]+O_z\eta,\\
 O_2&=O_s[C]+O_{ss}[A,A]+2O_{sz}[A,\eta]+O_{zz}[\eta,\eta]+O_z\zeta .
\end{aligned}                                                     \tag{20}
\]
The complete finite-N matrix D_N=Z_s[g_N]+Z_ss[h_N,h_N] is exactly
\[
 D_{N,ij}=\int h_N\left\{
 {\kappa_i\kappa_j\over q}\Lambda_D(qh_N)
 +{\kappa_i\kappa_j\over\bar q}\overline{\Lambda_D}(\bar qh_N)
 -\kappa_i\Lambda^c(\kappa_jh_N)-\kappa_j\Lambda^c(\kappa_ih_N)
 \right\}dS,                                                     \tag{21}
\]
where overline(Lambda_D) is the incoming conjugation, and
Lambda^c=Lambda_D-kappa^T Z_0^-1 (integral kappa_j (.) dS)_j.
No outgoing, incoming, finite-rank, cross-carrier or 33 term is removed.

Retain the current root averaging input
\[
 N\operatorname{Re}D_N=\tfrac12{\cal H}_{root}(K)
                                 +O(C_K\tau^2/N),                \tag{22}
\]
with
\[
 {\cal H}_{root}(K)_{ij}=\operatorname{Re}\int K:
 \{|q|^2\nabla(\kappa_i/|q|)\odot\nabla(\kappa_j/|q|)
              -\kappa_i\kappa_j\omega\otimes\omega\}\,dS,\quad
 \omega=\operatorname{Im}(\nabla q/q).
\]
The supplied sufficient averaging recipe still requires **24 profile derivatives**, as well as the complete fixed-body symbol, lift, density and smoothing-kernel constants. The new argument does not independently upgrade that author averaging input or reduce its derivative count.

For the decrement of R=Obs(U_B-U_D), the limiting direction is
\[
\begin{aligned}
 T_{rt}={}&\operatorname{Obs}E_D(q\widehat f)
 +\tfrac i4\operatorname{Obs}E_D(\widehat r/\bar q)
 +O_z{\cal L}^{-1}\operatorname{Re}Z_s[\widehat f]\\
 &-\tfrac14O_z{\cal L}^{-1}{\cal H}_{root}(K)
 -\operatorname{Obs}E_B(q_B\widehat f_B).
\end{aligned}                                                     \tag{23}
\]
Here q_B is the current outer field's own conormal. The ordinary root correction has the PLUS sign because the graph in (19) has -epsilon fhat. If K^plus/minus=lambda K0 plus/minus L_rhat, the term
-(lambda/4) O_z L^-1 H_root(K0) is common to both signs. Mean balance, a neutral divergence, and the six root equations do not remove it. Nothing here proves it vanishes or proves any actual target belongs to this changed range.

Let eta_N=-L^-1 Re Z_s[h_N]. Retain its full bound
|eta_N|<=E_L tau^2 N^-L and the actual first-jet leakage
\[
 \|O_s[h_N]+O_z\eta_N\|\le M_L^{rt}N^{-L},
 \quad M_L^{rt}=M_L+\|O_z\|E_L\tau^2.                  \tag{24}
\]
The old unretuned m_N cannot replace (24).

Put F=||fhat||_C1 and FB=||fhat_B||_C1, with extensions. The complete unabsorbed normalized error is bounded by
\[
\begin{aligned}
 {\cal E}_{L,C1}^{rt}\le{}&
 C_{av,rt}/N+M_L^{rt}\epsilon^{-1/2}N^{1/2-L}
 +D_1N^{2-L}+D_2N^{1-2L}\\
 &+\tfrac12 B_{2,rt}HG\sqrt\epsilon N^{9/2}
 +\tfrac18 B_{2,rt}G^2\epsilon N^6\\
 &+B_{3,rt}\sqrt\epsilon N^{9/2}(H+Gx/2)^3\\
 &+B_{2,rt}FH\sqrt\epsilon N^{3/2}
 +\tfrac12B_{2,rt}FG\epsilon N^3
 +(B_{2,rt}F^2+B_{2,B}F_B^2)\epsilon .
\end{aligned}                                                     \tag{25}
\]
C_av,rt includes the root term from (22). The D1,D2 contain exactly the mixed O_sz/O_zz and O_z L^-1 Re Z_sz/Z_zz combinations in (20), together with H E_L tau^2 and E_L^2 tau^4. The new N^(2-L) follows from (t^2/epsilon)||h_N||_C1 |eta_N|; no mixed root term disappears.

For clarity the three pure-phase remainders BEFORE division by epsilon are
\[
 \tfrac12B_{2,rt}HG\,t^3N^3,\quad
 \tfrac18B_{2,rt}G^2\,t^4N^4,\quad
 B_{3,rt}(tHN+t^2GN^2/2)^3.                            \tag{26}
\]
The ordinary line of (25) comes from integrating the derivative between the full retuned phase graph and that graph minus epsilon fhat. It includes ordinary/phase, ordinary/compensator and ordinary/ordinary root effects; the independent outer solve has its own quadratic term.

If x=sqrt(epsilon)N^(3/2)<=1, epsilon N^6<=sqrt(epsilon)N^(9/2). Therefore a sufficient compressed ledger is
\[
\boxed{\begin{aligned}
 {\cal D}_{L,C1}^{rt}={}&C_{av,rt}/N
 +M_L^{rt}\epsilon^{-1/2}N^{1/2-L}
 +D_1N^{2-L}+D_2N^{1-2L}\\
 &+C_{R,rt}\sqrt\epsilon N^{9/2}
 +C_{H,rt}\sqrt\epsilon N^{3/2}
 +C_{G,rt}\epsilon N^3+C_{O,rt}\epsilon .
\end{aligned}}                                                   \tag{27}
\]
One can take C_R,rt=B2,rt HG/2+B2,rt G^2/8+B3,rt(H+G/2)^3 and the other constants directly from (25). They are NEW C1 retuned caps, not the old unretuned constants relabeled.

Along the whole path, leakage has factor u; averaging/root-mixed terms u^2; h,g and the leading cubic term u^3; g,g u^4; and ordinary mixing u^3,u^4,u^4. The cubic bracket is (H+uGx/2)^3. Division is by fixed epsilon. A universally u^2-scaled error near u=0 is still not justified.

For finite wall allowances through J>=2, the same all-small selector can now use L>max{5,J+1}, beta=1/(2L-1), and N_epsilon bounded by C epsilon^-beta. Include large fixed lower thresholds for C_av,rt/N, D1 N^(2-L), D2 N^(1-2L) and the leakage. The cubic exponent 1/2-(9/2)beta is positive. The required profile order remains at least max{L,J+3,24}, increased to the actual field/chart order when those tests are included. Every root/interpolation test remains required. This gives sufficiently small prescribed amplitudes in the demonstrated chart, not qualification at the useful epsilon=theta e of the actual residual.

**7. Exact chart audit: where a genuine C1 loss can occur.**

The following distinctions are essential for using (27).

(a) With a fixed-reference displacement chart Phi(s,z)=Id+Es+V(z), where V is the original smooth finite-dimensional control displacement expressed in that chart, (13) follows from the C3 map z->V(z) into C1. If V is analytic in z, the whole root/forward map is real analytic in these variables. No spatial analyticity of V is needed for this additive assertion. One must actually use this physical chart, not identify it with a different composed family.

(b) There is also an exact composition implementation using the ORIGINAL tuning maps Psi_z and graphs s: explicitly declare
\[
                    \Phi(s,z)=\Psi_z\circ(\operatorname{Id}+Es).
 \tag{28}
\]
The knobs are applied LAST. All graph/knob and ordinary/knob interactions are retained. On a fixed compact set, the C3-to-C1 bounds require only the finite mixed derivatives
partial_z^a D_x^b Psi_z with a+b<=4 (and the usual compact neighborhood bounds). These are derivatives of the FIXED smooth control family, not higher derivatives of s. Indeed
\[
 D_x\Phi=D\Psi_z(x+Es(x))(I+D Es(x)).
\]
Three parameter derivatives of this expression differentiate Es at most once in x. Standard chain/product differentiation proves (13). Fixed smooth controls have these finite bounds at this fixed h. This produces a genuine physical C3 family, with exact moment transport, through the same body, same original controls and same root Jacobian. Full analytic dependence on s would additionally require an analytic Nemytskii map; smooth spatial cutoffs alone do not give it.

At the base, (28) has the same graph and tuning first derivatives. The exposed carrier and compensator supports miss the tuning supports, so pure exposed graph/tuning compositions agree there. Ordinary mixed derivatives may differ between composition conventions; (20), (25) retain the derivatives of the CHOSEN family. Replacing an already fixed convention by (28) requires declaring that change and checking the resulting ordinary/mixed family. It is not silently authorized by a Taylor estimate.

(c) Conversely, for the graph applied LAST,
\[
                \widetilde\Phi(s,z)=(\operatorname{Id}+Es)\circ\Psi_z,
\]
the coefficient derivative already contains
\[
 \partial_zD_x\widetilde\Phi
 =D^2(Es)(\Psi_z)[\partial_z\Psi_z]D\Psi_z
              +(I+D Es(\Psi_z))\partial_zD\Psi_z.       \tag{29}
\]
In general this cannot be bounded by ||s||_C1 uniformly. On a patch with translation in an oscillating coordinate, a direction N^-1 sin(Nx) has bounded C1 norm but its contribution to the first knob derivative of the Jacobian grows like N. Joint graph/knob second derivatives already lose a spatial derivative; third total jets include D3s, and three knob derivatives at a nonzero graph can require D4s. This is a coordinate-composition loss in the FULL pulled coefficients, before solving a PDE. A special normal-fiber-preserving control/extension can avoid this term; that requires its actual formula, and the generic example is not a claim that the original six controls necessarily exhibit the loss.

Separation removes this particular issue for the exposed carrier. It does not remove it for every ordinary full-wall profile. Fixing such a smooth profile can give finite higher-seminorm constants, but that would not prove a C1 operator bound uniform over arbitrary ordinary directions. Nor can boundary Cauchy estimates repair (29).

The current R4 P9/P10 text permits a fixed-reference normal-graph/coefficient description but does not provide one explicit global composition formula. Thus the strongest warranted handoff is: (27) is fully supported for (a), or the explicitly declared actual composition (b); a literal implementation of (c) has not passed the requested C1 full-coefficient test. Check this small interface before claiming the upgrade for that implementation. There is no unresolved derivative loss in (1)-(17) once (13) is established. This chart qualification is separate from, and does not solve, R5's actual range problem.

**8. Geometry, original costs and what remains unpaid.**

All previous geometry prices survive. At wall order j the non-tuning displacement/variation is bounded by
\[
 d_j=H_j\sqrt\epsilon N^{j+1/2}
             +\tfrac12\widetilde G_j\epsilon N^{j+2}
             +\epsilon F_j,\qquad d_j^B=\epsilon F_j^B.
 \tag{30}
\]
Use the actual extension/composition constants. Add the ENTIRE existing tuning debit
\[
 T_j^{tune}\le C_{tune,j}C_{root}(\tau^2 A_1+B_1)
 \tag{31}
\]
on the root neighborhood where that localized/global estimate is paid. Its C1 part is general motion in the inverse tests. Neither the root Jacobian inverse nor the full physical inverse is replaced by a harmless constant.

Normals/area require wall order j+1, curvature and the safe general regraph estimate j+2. Reach, gap and channel eligibility retain their C2 and displacement tests. In particular the local carrier-slope area term is epsilon N^3 at order zero. The prior conservative full-field/conormal order j+6 and actual q-chart order j+10 remain; their phase-profile costs j+9 and j+13 remain on declared finite seminorm boxes. First-H prefix costs remain in a cumulative path. A C1 Taylor bound for a separated observer does not improve any of these quantities by itself.

The preceding derivation establishes a local forward Taylor price, with all root/carrier/ordinary/source terms present. It does not supply the actual changed-target range, charged modal projection, divisor or optical tests, common-neutral cancellation, useful-amplitude feasibility, frozen-state renewal, summable C-infinity geometry or an exact pair. Budget R5 owns the actual retuned range; this advice does not duplicate that task. A failed sufficient price test is not an impossibility result.

Primary-source cross-check only: [Hiptmair–Schwab–Spence, Frequency-Explicit Shape Holomorphy, Lemma 4.5 and the adjacent variational estimates](https://www.sam.math.ethz.ch/sam_reports/reports_final/reports2024/2024-21.pdf) distinguish C1 coefficient bounds from the C2 bounds needed for spatial coefficient gradients. Their penetrable star-shaped setting and frequency-uniform hypotheses are not imported here. Equations (1)-(17) give the needed fixed-body argument directly, retaining the complete inverse price.

ZERO Goal tools, actors, gates, credentials, private memory, mathematical computation, publication or automatic successor. Same nativehome/account/model and existing main Goal. All new mathematics is ADVICE_ONLY.
