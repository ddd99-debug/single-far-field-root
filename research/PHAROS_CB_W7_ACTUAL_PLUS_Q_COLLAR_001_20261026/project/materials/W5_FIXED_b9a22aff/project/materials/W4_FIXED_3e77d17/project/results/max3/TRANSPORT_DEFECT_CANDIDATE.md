# Complete density transport with a low-order weighted defect price

**AUTHOR/UNVERIFIED — max3, W4, 2026-10-24.** No verifier call, accepted fact, finite half-block, or new endpoint is claimed. This is one carrying candidate, conditional on the precisely scoped historical physical input. Its conclusion is a transport estimate, not a claim that the new sufficient payment has already been met.

本稿给出一条新的候选运输估计：保留实际 q、物理密度和完整 Poisson/DtN 的相关性，消去相位项的曲率项及一阶主部，把运输缺陷中的运动价格从累计 C6 位移改为带尾权重的边界 L2 速度积分。固定安全环境给出系数的前向低阶界；W3 载波的显式运输幅度由 delta N^6、delta^2 N^9 改为 delta、delta^2 N^3。完整 C6 几何费用并未降低，权重一和 e0/128 的实际联立支付仍未完成。

## 1. Fixed input, hypotheses, and the candidate statement

The physical input is exactly D0=D_W2,new at the fixed W3 submission bc5a47508897c68d64dc753f9e2de093edb02d4e, with the original B,k>0,d, coefficient-one plane p(x)=exp(ik d·x), finite n, positive h, complete own exterior and all modes. The W2 source is 7c793d3864012fd50b6eaceb048862e33ebc72d8 and the W1 source is 0d22f1192ab2bcc851446658ff98190d6d279c97. Their initial-source/six-root existence and scoped endpoint interfaces remain external premises, not newly verified predecessors. The input/read hashes are in READING_LEDGER.md and INPUT_HASHES.sha256.

Let Gamma0=partial D0. On a smooth actual path D_t=Phi_t(D0), Phi_0=Id, let Gamma_t=partial D_t. The ambient maps fix a neighborhood of B's wall and of the sphere Sigma={|x|=45/k}; their supports lie inside radius44/k. Assume the entire path lies in the fixed safe C6 environment of W3 author001 PROOF section1, with its complete outgoing45/incoming56 inverses, uniform collar/atlas margins, gap, reach, channel clearances and retained nonzero support margins. This is an eligibility assumption on paths to which the estimate applies. It does not construct a unit-weight path.

Write U_t for the actual total Dirichlet field, q_t=partial_(nu_t) U_t, and H_t=div_(Gamma_t) nu_t, where nu_t points from material into fluid. Let E_t^+ and Lambda_t^+ be the COMPLETE outgoing Dirichlet Poisson and material-normal DtN operators, and Lambda_t^- the corresponding incoming map. All boundary integrals use physical dS_t. The incoming map here is the conjugate same-radius problem; it does not replace the separately required incoming56 control inverse.

Let real smooth initial controls phi0,r0 have compact support in the paid nonzero-q patch, with integral_Gamma0 r0 dS0=0. Transport exactly by

    phi_t o Phi_t = phi0,
    r_t o Phi_t = r0/J_t,
    (Phi_t|Gamma0)^* dS_t = J_t dS0.                         (1)

J_t is the CUMULATIVE physical surface Jacobian, not the scalar normal factor and not a single-step Jacobian. Put

    K_t=Obs E_t^+(q_t phi_t + (i/4) r_t/conj(q_t)).          (2)

Obs includes the volume field and complete FF4 in
Y=H2({46/k<|x|<54/k}) direct-sum H2(S2), with the W2 convention for its derivatives. Here S2 is the unit sphere, X=H2({50/k<|x|<52/k}) direct-sum H2(S2), and U_B is the actual total field of the fixed outer material B under the same incident plane. Boundary H1 and L2 norms use the induced metric and physical area. Let v_t=dot(Phi_t) o Phi_t^{-1}; on Gamma_t set f_t=v_t·nu_t and w_t=v_t-f_t nu_t.

The support condition is explicit: there is a real smooth cutoff chi_t which is one on a neighborhood of supp(phi_t) union supp(r_t) union supp(v_t|Gamma_t), supported in a paid region where |q_t|>=q_*>0. Its C1 norm and the distance to the zero/outer-chart sets are bounded by the fixed buffer data. For the W3 graph path these sets consist of the transported original supports and the current complete carrier supports. Section6 explains when the existing buffers provide this condition and how an actual cutoff alteration is charged if they do not.

**Candidate proposition.** There are finite constants C_o,C_r, constructed from the fixed safe environment's complete forward inverse, Laplace comparison, collar/trace/atlas, separated observation-kernel, q and reciprocal-support bounds, such that

    ||dot K_t||_Y
       <= (C_o ||phi0||_H1(Gamma0) + C_r ||r0||_L2(Gamma0))
                                      ||v_t|Gamma_t||_L2(Gamma_t).       (3)

These constants do not use a successful control or halving path in their definitions. They can be bounded uniformly on the fixed C6 environment using only its finite-order bounds, not derivatives above six. In particular no carrier frequency reappears in them through an unpriced high-order symbol seminorm. The exact, sharper normal/tangential bound (15) below can be retained instead of (3).

For finite endpoints D_i, i=0,...,M, let K_i be (2) and let a_i>=0, i=0,...,M-1, with sum a_i=1. For segment j define

    A_j=sum_(i=j+1)^(M-1) a_i,
    d_j^surf=integral_0^1 ||v_(j,u)|Gamma_(j,u)||_L2 d u,
    P_tr=(C_o ||phi0||_H1 + C_r ||r0||_L2)/e0,
    e0=||Obs(U_B-U_D0)||_X>0.                              (4)

Then the complete weighted defect obeys

    ||sum_i a_i(K_i-K0)||_Y
             <= e0 P_tr sum_(j=0)^(M-2) A_j d_j^surf.       (5)

Thus the NEW transport payment is

    P_tr sum_(j=0)^(M-2) A_j d_j^surf <= 1/128.             (6)

This is an actual-path upper estimate replacing the W3 sufficient C_K H4-pair times C6-displacement estimate. It is not asserted to be numerically or symbolically paid on a selected unit-weight path. The estimate may be combined with the old bound by taking their minimum. No generic signed cancellation between path segments is asserted.

## 2. Exact material derivative and cancellation before norms

In this section suppress t. Material differentiation of (1) gives

    dot(phi)=0, dot(r)=-r(H f+div_Gamma w).                  (7)

The derivative of the original total field has zero incident derivative and boundary value -q f, hence U'=-E^+(q f). On the wall, U=0 and the Helmholtz equation imply partial_nu^2 U=-Hq. Differentiating q at a moving wall point, the derivative of the unit normal is perpendicular to nu, whereas grad U=q nu. Therefore

    dot(q)=-Lambda^+(q f)-H f q+w·grad_Gamma q.             (8)

These are derivatives in the pulled weak solution and its collars, not values of U through solid material. The unchanged original-plane load and complete inverse justify differentiation as in W3 section1 and W2 section1.

For z=E^+(g), g=q phi+i r/(4 bar q), the Eulerian derivative has boundary value

    z'|Gamma=dot(g)-f Lambda^+g-w·grad_Gamma g.

Substitute (7)-(8), retaining complex conjugation and the fact that f is real. The boundary datum of z' becomes

    -phi Lambda^+(q f)-f Lambda^+(q phi)-H f q phi
    +(i/4){r Lambda^-(bar q f)/bar q^2-f Lambda^+(r/bar q)}
    -q w·grad_Gamma phi-(i/(4 bar q)) div_Gamma(r w).        (9)

In particular, -Hfr/bar q from the density derivative cancels +Hfr/bar q from the reciprocal-conormal derivative EXACTLY. This cancellation would be lost by bounding the density and q changes separately. The ordinary curvature term remains.

For every observation coordinate/derivative I in the full Y norm, let k_I be its complete physical Poisson kernel. Put Phi_k(z)=exp(ik|z|)/(4pi|z|). Explicitly k_I is the corresponding observation derivative of

    k_x(y)=partial_(nu_y) Phi_k(x-y)-Lambda^+[Phi_k(x-.)](y),
    k_omega^FF4(y)=partial_(nu_y) exp(-ik omega·y)
                              -Lambda^+[exp(-ik omega·.)](y).

The FF4 kernel has no additional 4pi factor. All observation derivatives through two are taken before Lambda, as in W2 (2.1)-(2.3). The index I consists of the finite derivative labels together with their volume or sphere observation variable. Write integral_I |Z_I|^2=||Z||_Y^2, using finite orthonormal sphere frames and the original covariant convention.

Bilinear Green reciprocity on the complete exterior gives

    integral a Lambda^+ b dS = integral b Lambda^+ a dS,
    integral a Lambda^- b dS = integral b Lambda^- a dS.

There is no complex conjugation in these transpose identities. The outgoing-outgoing (respectively incoming-incoming) outer Wronskians cancel. Conjugation of Lambda^+(qf) is Lambda^-(bar q f). Applying these identities to (9) and integrating its tangential divergence yields

    dot K_I = integral_Gamma { f (O_I+P_I) + w·(T_I+S_I) } dS,             (10)

where

    O_I=-q Lambda^+(k_I phi)-k_I Lambda^+(q phi)-H k_I q phi,
    T_I=-k_I q grad_Gamma phi,
    S_I=(i/4) r grad_Gamma(k_I/bar q),
    P_I=(i/4){bar q Lambda^-(k_I r/bar q^2)
                                  -k_I Lambda^+(r/bar q)}.

Set a=r/bar q, extended by zero, and b_I=chi k_I/bar q, also extended by zero. Since chi=1 near the supports of r and f, the normal phase contribution in (10) is exactly obtained by replacing P_I with

    P_I^c=(i/4){bar q [Lambda^-,M_(b_I)] a
                                      +k_I (Lambda^- - Lambda^+)a}.     (11)

Here M_b is multiplication by b. Equality (11) is claimed on supp f, which is all that (10) uses. Likewise S_I=(i/4)r grad b_I on supp r. No division by q at another wall zero occurs.

The order-one principal terms in (11) cancel. The remaining commutator is order zero and Lambda^- - Lambda^+ is smoothing in the classical description of the full smooth exterior. For the actual low-order PRICE we will not bound a long symbol expansion: the next section proves the needed L2 bounds using a Laplace comparison and the full Helmholtz inverse. This prevents a hidden requirement for high carrier derivatives.

## 3. A full-operator L2 price with only low-order geometry

### 3.1 Exact external input and its restricted application

The only new paper input is Zhongwei Shen, *Commutator Estimates for the Dirichlet-to-Neumann Map in Lipschitz Domains*, arXiv:1308.6226v1 (2013), Theorem1.1. Its full statement used here is: on a bounded Lipschitz domain Omega in R^d, for a real uniformly elliptic symmetric Holder-continuous coefficient matrix A of a second-order divergence-form elliptic system, the outward conormal Dirichlet-to-Neumann operator N_A satisfies

    ||N_A(g f)-g N_A f||_L2(partial Omega)
            <= C(A,Omega) ||g||_C^(0,1)(partial Omega) ||f||_L2,

for every real vector-valued Lipschitz f and scalar Lipschitz g on partial Omega. The paper defines N_A using the weak Dirichlet solution of -div(A grad u)=0, not an outgoing Helmholtz solution. We use only A=Id and the scalar equation; applying the real estimate to real and imaginary parts supplies the complex version with a fixed enlarged constant. The current arXiv version is v1. The statement, definitions, bilinear mechanism and proof through section4 were personally read from the saved PDF/text. Native theorem search returned unrelated results twice; the exact paper was located by primary-source web fallback. No unrelated hit is cited.

Apply this theorem to Omega=B_(45/k) minus closure D with Dirichlet data zero on its outer sphere. This domain includes EVERY fluid region/channel of the truncated complete exterior. Denote the harmonic extension by H_L a and its material-normal trace on Gamma by L a. Thus L is the NEGATIVE of the inner block of Shen's outward operator. The sign has no effect on the norm. Extend a by zero on the outer sphere, and extend b by zero there as well. The latter extension has norm at most a fixed geometry factor times ||b||_C1(Gamma), including dist(Gamma,Sigma)^-1 ||b||_infinity. No zero boundary value is imposed on a physical Helmholtz field.

This yields a forward constant C_Sh with

    ||[L,M_b]a||_2 <= C_Sh ||b_tilde||_C^(0,1)(partial Omega)||a||_2.      (12)

Uniformity is paid by the fixed finite boundary charts, their radii, overlaps, separation and Lipschitz constants. Shen's proof uses those chart data, ellipticity and square-function/bilinear constants. On the fixed C6 neighborhood these data remain bounded. Equivalently one may pull the harmonic comparison back to Omega0: the real symmetric coefficients det(F)F^-1 F^-T are uniformly elliptic with a bounded C1 norm, and boundary norm/normal-density conversions have bounded Jacobians. There is no dependence on a high derivative of a carrier.

### 3.2 The Helmholtz difference is bounded on L2, with its entire inverse retained

Here is a direct price for Q^pm=Lambda^pm-L. Define the following forward constants on the actual complete Omega; their uniform versions use its fixed safe environment.

* C_D bounds ||H_L a||_L2(Omega) by C_D||a||_L2(Gamma). It follows by transposition: for F in L2(Omega), solve -Delta z=F with zero trace on the ENTIRE boundary; the coercive inverse plus the C1,1-domain H2 estimate bounds ||partial_n z||_L2 by C_D||F||_2, and Green's identity pairs that trace with a. This is a nonsingular Laplace comparison, unrelated to physical resonances.
* C_out bounds ||partial_R H_L a||_H^(-1/2)(Sigma) by C_out||H_L a||_L2(Omega). The free collar at Sigma is separated from Gamma, H_L a vanishes on Sigma, and local Dirichlet estimates on that fixed collar prove the bound.
* K45 bounds the complete incoming and outgoing weak inverses on Omega with zero inner trace. Conjugation equates their norms at this SAME radius. This is W3's actual outgoing45 bound; its full resonance dependence remains.
* C_tr is the H1-to-H1/2 outer trace bound; C_2 is the local H2 estimate on an inner collar for zero-Dirichlet Helmholtz solutions, followed by the normal trace into L2.

For smooth a, set z^pm=E^pm a-H_L a on Omega. It has zero inner trace and solves

    (Delta+k^2)z^pm=-k^2 H_L a,
    (partial_R-Lambda_Sigma^pm)z^pm=-partial_R H_L a on Sigma.

The complete weak inverse gives

    ||z^pm||_H1 <= K45(k^2+C_tr C_out) C_D ||a||_2.

The inner homogeneous Dirichlet H2 estimate gives

    ||Q^pm a||_2 <= C_T ||a||_2,
    C_T=C_2 [K45(k^2+C_tr C_out)+k^2] C_D.                (13)

All norm-conversion constants can be included in C_2,C_tr,C_D. Smooth density and completion extend this inequality to L2. Both full incoming/outgoing operators are retained. In particular

    ||Lambda^- - Lambda^+||_(L2->L2) <= 2 C_T,
    ||[Lambda^-,M_b]||_(L2->L2)
       <= C_Sh ||b_tilde||_Lip + 2 C_T ||b||_infinity.      (14)

The second term is the actual complete exterior correction, not a deleted smoothing remainder.

For the ordinary coefficient define C_Lambda to bound Lambda^+:H1(Gamma)->L2(Gamma). A forward price is C_Lap+C_T. The bounded-domain harmonic map L has H1/2->H^-1/2 energy and H3/2->H1/2 elliptic estimates; interpolation gives its H1->L2 bound C_Lap, with the fixed boundary-chart interpolation constants included. Thus this price also needs only low-order geometry and the full K45 correction.

### 3.3 Observation and conormal constants remain low-order

Let

    Q0=||q||_infinity, Q1=||q||_W^(1,infinity), H_max=||H||_infinity,
    P_k,l=(integral_I ||k_I||_W^(l,infinity)(Gamma)^2)^(1/2), l=0,1,
    B0=(integral_I ||b_I||_infinity^2)^(1/2),
    B_Lip=(integral_I ||b_I_tilde||_Lip(partial Omega)^2)^(1/2),
    B_grad=(integral_I ||grad_Gamma b_I||_infinity^2)^(1/2).

These mixed norms mean L2 over the observation index AFTER the scalar boundary supremum. We do not infer a Hilbert-valued Lipschitz commutator theorem from scalar estimates. Apply (12)-(14) for each observation component and then integrate their squares.

The W2 kernel construction (2.1)-(2.3) with m=1 prices P_k,1 by separated free-source derivatives, normal/chart bounds and the full map Lambda:H4->H3. That latter fixed-order bound is uniform in a C6 environment: after a trace lift, apply the local Dirichlet estimates at H4 and H5 and interpolate. The pulled coefficients are rational functions of D Phi with derivatives through four bounded by the C6 ball; the finite fixed D0 charts and full weak inverse are retained. The H5 estimate uses W4,infinity coefficients and three source derivatives; the flattening/tangential-difference-quotient induction used in W3 section1 extends by one derivative with exactly these inputs. Boundary data for the free-source kernel have the necessary H^(9/2) bound from derivatives through five and the positive observation gap. The normal trace and surface H3-to-C1 embedding supply the required C1 bound. Observation derivatives through two are taken first, with their own separated free-source bounds.

For clarity, the one extra collar induction is finite. Apply the H4 Dirichlet estimate to a tangential derivative of the lifted zero-trace solution. The expanded commutators use derivatives through four of the leading coefficients and through three of the mass coefficient, and already controlled derivatives through four of the solution. This gives every fifth derivative with a tangential index. Differentiate the flattened equation solved for its second normal derivative three times normally to recover the remaining pure fifth derivative; the nonzero normal principal coefficient is bounded below. The forcing needs H3. Nested cutoffs and the complete H1 inverse bound close these estimates. This is the next step of the supplied 9c original, Part II.2 (R13)-(R15), not an assertion of all-order uniformity.

The total field has zero inner trace, so the same collar estimate, or W3 (1.3), bounds Q1. Curvature H_max uses C2 geometry. On supp chi, q_* and Q1 bound chi/bar q in C1 by the product and reciprocal rules. They therefore bound B0,B_Lip,B_grad from P_k,1 and the paid C1 cutoff. Physical area, finite chart conversions, and the outer-sphere gap are included. These are finite FORWARD constants on the fixed environment, not suprema over successful paths. No C8 observation test, high-order carrier symbol, or C6 norm of the velocity is used in this transport price. The separate W3 realization still needs its higher-order constants.

## 4. Quantitative derivative estimate and positive tail weights

The following coefficients bound the four terms of (10)-(11):

    c_on=C_Lambda(Q0 P_k,1+P_k,0 Q1)+H_max P_k,0 Q0,
    c_ot=P_k,0 Q0,
    c_rn=[Q0(C_Sh B_Lip+2 C_T B0)+2 P_k,0 C_T]/(4 q_*),
    c_rt=B_grad/4.

Cauchy-Schwarz on Gamma, the H1 product inequality, (14), and integration over I give

    ||dot K||_Y <= ||f||_2(c_on||phi||_H1+c_rn||r||_2)
                    +||w||_2(c_ot||phi||_H1+c_rt||r||_2).  (15)

This follows directly from the complete combined response. In particular no norm of dot q is taken separately. Both the Hf density/conormal cancellation and the incoming/outgoing commutator cancellation are used in c_rn.

Let J_min,J_max bound the cumulative J_t, and let s_min bound the smallest tangential singular value of D Phi_t. These positive quantities follow from the fixed safe ambient maps. Formula (1) gives

    ||r_t||_2 <= J_min^(-1/2)||r0||_2,
    ||phi_t||_H1 <= sqrt(J_max) max(1,s_min^-1)||phi0||_H1.                (16)

The first identity uses integral |r_t|^2 dS_t=integral |r0|^2/J_t dS0; no derivative of r is spent. The second is the tangential chain rule. Choose uniform forward majorants for the c's and define

    C_o=(c_on+c_ot)_bound sqrt(J_max) max(1,s_min^-1),
    C_r=(c_rn+c_rt)_bound J_min^(-1/2).

Since ||f||_2 and ||w||_2 are each <=||v|Gamma||_2, equations (15)-(16) prove (3).

For the finite sequence, the exact finite algebra is

    sum_i a_i(K_i-K0)
      =sum_(j=0)^(M-2) A_j(K_(j+1)-K_j)
      =sum_(j=0)^(M-2) A_j integral_0^1 dot K_(j,u)du.     (17)

Every A_j is nonnegative. Applying (3) inside (17) proves (5). The last segment to D_M does not appear in this transport defect; its realization error and physical cost still appear in the block ledger. For M=1 the defect is exactly zero. The entire signed integral in (17) may be retained if there is additional actual directional information; positivity of the a_i alone supplies no signed gain.

## 5. Exact binding to the W3 graph construction and the changed price row

On segment j the actual W3 tubular map restricted to Gamma_j is

    Psi_(j,u)(y)=y+rho_j(u,y) nu_j(y),
    rho_j(u)=u delta_j hbar_(N_j)
              +(u^2 delta_j^2/2) gbar_(N_j)+u^2 a_j phi_j,
    a_j=delta_j^2/(e0 N_j),                              (18)

on the nonzero-r branch. The bars normalize the current transported pair by the FIXED e0. In particular the mean-zero pair is not renormalized by e_j. The full gbar contains the complete current DtN and every cross carrier. At a point of the moving wall,

    v_(j,u)(Psi_(j,u)y)=partial_u rho_j(u,y) nu_j(y).

Let J_graph,j,max bound the physical area factor of this single graph, and let S_j be a fixed support containing its three profiles on Gamma_j. Change variables in the boundary velocity norm and integrate the three terms of partial_u rho:

    d_j^surf <= sqrt(J_graph,j,max area(S_j)) G_(j,0),
    G_(j,0)=A_h,0,j delta_j
             +(A_g,0,j/2)delta_j^2 N_j^3+a_j||phi_j||_C0.                (19)

One can use the whole area(Gamma_j) if desired. This single-graph Jacobian is used ONLY to compute a velocity norm; it never replaces the cumulative J_t in (1).

The explicit coefficients in (19) are obtained from W3 (5.2) with m=0. Along a graph, tangential velocity relative to its current normal need not vanish. It has already been included in (15). More precisely, with S_j^shape=D_(Gamma_j)nu_j the current reference shape operator, when ||rho_j S_j^shape||<1/2, the current unit normal formula gives

    |w_(j,u)| <= 2 |partial_u rho_j| |grad_(Gamma_j) rho_j|,
    |f_(j,u)| <= |partial_u rho_j|.

Thus a further paid bound may use c_rn,c_on for the normal part and the smaller G_(j,1) factor for the tangential part. Bound (19) does not need that refinement.

With P_phi,0,j=||phi_j||_C0/e0, the explicit velocity price per unit weight is

    G_(j,0)/a_j
       =e0[A_h,0,j N_j/delta_j+(A_g,0,j/2)N_j^4+P_phi,0,j].              (20)

The corresponding W3 order-six graph majorant per unit weight was

    e0[A_h,6,j N_j^7/delta_j+(A_g,6,j/2)N_j^10+P_6,j],

before extension/composition factors. Equation (20), inserted in (5), removes six explicit frequency powers from each carrier contribution to TRANSPORT, and uses the actual ordinary C0 profile rather than a whole-pair C6 price. The response coefficient uses only H1 of phi0 and L2 of r0, available from the existing H4 selection price without high-order mollifier powers. Its uniform low-order construction was essential; mere finiteness of a high-symbol constant would not justify this comparison.

For a_i=t fixed at one phase step, delta=sqrt(t e0 N), the displayed transport amplitude is proportional to sqrt(t e0) N^(1/2)+t e0 N^4 plus the ordinary amplitude. The old C6-displacement amplitude has the corresponding powers N^(13/2),N^10. These are price comparisons, not claims of monotonic actual response or a lower bound on geometry.

For r_j=0, omit hbar,gbar,N_j,delta_j altogether. The ordinary graph rho_j(u)=u a_j phi_j gives

    d_j^surf <= sqrt(J_graph,j,max area(S_j)) a_j||phi_j||_C0,

and (5) remains valid with r0=0. No fictitious oscillatory background is introduced.

The scalar amplitude price (19) does NOT pay a whole C6 path. Its actual ambient debit still is integral||v_(j,u)||_C6, with the full tubular extension, composition and inverse prices. All W3 leakage, complete quadratic response, ordinary/phase mixing, integer window, delta N^3, analytic-ball and higher-order realization checks remain required. The present candidate improves exactly the weighted transport row.

### 5.1 A sharper substitution when a profile geometry ledger is already paid

Choose the forward carrier majorants monotonically, so A_h,6,j>=A_h,0,j and A_g,6,j>=A_g,0,j. Enlarging a previously displayed upper coefficient this way changes no control. Define the explicit phase profile majorant

    G_6,j^phase=A_h,6,j delta_j N_j^6
                         +(A_g,6,j/2)delta_j^2 N_j^9.

Let C_area bound sqrt(J_graph,j,max area(S_j)) along the finite path. Exact scalar transport gives ||phi_j||_C0=||phi0||_C0. Consequently (19) and (5) yield the additional useful relation

    ||sum a_i(K_i-K0)||_Y/e0
      <=P_tr C_area [sum_j A_j N_j^(-6) G_6,j^phase
                  +(||phi0||_C0/2)(1-sum_i a_i^2)].        (20a)

Indeed, each of the two phase terms in G_0,j is at most N_j^-6 times its displayed G_6,j^phase term, and

    sum_j A_j a_j=sum_(j<i) a_j a_i=(1-sum_i a_i^2)/2.

Thus a construction which separately pays the explicit weighted profile majorant B_6^phase=sum_j A_j G_6,j^phase and has N_j>=N_min on active phase segments obtains

    ||defect||_Y/e0 <=P_tr C_area
       [N_min^(-6) B_6^phase
                   +(||phi0||_C0/2)(1-sum_i a_i^2)].       (20b)

This names the two residual issues more accurately: high-frequency phase motion is discounted by six powers in the transport row, while ordinary drift has a positive second weight moment and is not removed by fine subdivision. B_6^phase is an explicit profile majorant from the actual selected graphs; it is NOT inferred from a bound on actual ambient debit by reversing c_6<=D_6 G_6. A sufficient construction that already sums D_6 G_6 with D_6>=1 can pay this profile majorant as well. With phi0=0 the ordinary term is absent. Frequencies meeting this transport test must still fit the full realization and C6 geometry window.

## 6. Support buffers, relocation, and exact mean zero

First, (1) gives integral_Gamma_t r_t dS_t=integral_Gamma0 r0 dS0=0 for every intermediate t. Realness is preserved because J_t is real positive. The independent scalar normal factor is never identified with J_t.

If S_buffer,0 is an expanded reference support buffer on which |q0| has a positive minimum, W3's C1 conormal perturbation makes |q_t o Phi_t| stay positive there. A fixed initial cutoff transported through Phi_t then has a bounded C1 norm and stays in that nonzero region. Current carrier supports must also lie inside a buffered current q annulus; they arise from the complete annular divergence lift and the full compensator, whose support is contained in the hbar support. The support of phi_j must be included. The union of these compact sets can be covered by the paid nonzero-q buffers and one can take chi_t=1 near the union. The width and C1 cutoff price must be read from those ACTUAL sets; closeness of q alone without a positive chart/support buffer would not suffice. No claim is made that an arbitrary transported support automatically fits an unchanged smaller q-coordinate square.

The cutoff chi_t in (11) changes only the algebraic test extension. It does not cut the controls and incurs no control error. If instead one physically relocates/cuts a control by a smooth eta, choose a real smooth beta supported in a valid nonzero-q buffer with integral beta dS=1, and set

    phi_new=eta phi,
    c=integral eta r dS=integral (eta-1)r dS,
    r_new=eta r-c beta.                                  (21)

Then r_new has exact physical mean zero. The added response is exactly

    Delta K=Obs E^+(q(eta-1)phi
                  +(i/4)[(eta-1)r-c beta]/bar q).         (22)

It must be charged, for example by the separated complete kernel bound

    ||Delta K||_Y <= P_k,0 [||q(eta-1)phi||_L1
                    +(1/4)||[(eta-1)r-c beta]/bar q||_L1].              (23)

For endpoint changes the weighted sum of these errors is additional to (5); a continuously altered transport has the corresponding differentiated source term. This candidate uses exact transport (1), so (21)-(23) are a specified fallback cost, not a free alteration of a control. If the current path cannot supply the stated buffers, applicability of this estimate is a remaining unpaid row.

## 7. Failed stronger claims and the first unpaid formula

1. **Unweighted global splitting.** Splitting changes of E,q,J before exploiting (9)-(11) reproduces W3 C_K H4-pair times C6 map displacement. It loses the two exact phase cancellations and does not improve the actual budget relation.
2. **Automatic signed cancellation from positive weights.** Even for an abstract smooth response K(s)=K0+sZ with nonzero Z and cumulative s_i=sum_(j<i)a_j, direct summation gives sum a_i(K(s_i)-K0)=(1-sum a_i^2)Z/2. Fine equal subdivision tends to Z/2, not zero. This is counterpressure to an algebraic inference, NOT a scattering counterexample or an actual D0 obstruction.
3. **Using only 'order zero' without a price.** A high-symbol commutator bound could hide carrier-frequency dependence in current q/kernel/atlas seminorms. Section3 avoids that particular gap by proving an L2 Helmholtz-minus-Laplace bound and applying the low-regularity theorem. It retains all forward inverse costs. No favorable small value of C_T or C_Sh is inferred.
4. **Splitting away total geometry.** Under fixed e0, smaller phase weights can increase sum delta_j and the certified C6 cost per weight. Equations (19)-(20) do not overcome that fact and do not supply a necessary lower bound.

For the improved transport route the first UNPAID actual comparison is now

    P_tr sum_(j=0)^(M-2) A_j sqrt(J_graph,j,max area(S_j))
       [A_h,0,j delta_j+(A_g,0,j/2)delta_j^2 N_j^3
                                           +a_j||phi_j||_C0] <=1/128,  (24)

SIMULTANEOUSLY with sum a_i=1, the complete realization error sum<=e0/128, and the genuinely available C6/higher geometry and path/restart budgets. No actual finite M,N_j,delta_j satisfying all these comparisons is furnished here. In a one-step block the transport row is zero and the known ordinary/phase realization and geometry rows remain the decisive unpaid conditions.

This is therefore a new AUTHOR-level target-price partial candidate, not W4_FINITE_HALF_BLOCK_PROVED and not W4_SCOPED_OBSTRUCTION. After a reserved independent review, it could replace the old transport row in the same-instance block search. It does not provide new physical inputs, revise a frozen prefix, or turn an upper-estimate failure into impossibility.

## 8. Dependencies and evidence boundary

* No fact predecessors: current project fact_search returned no accepted W4 facts.
* W3 author001 PROOF (SHA256 fc55a6c579ec56db20a0c555c5a5f15371485e633c0448c8c25952499c19cade), sections1,3,5,7 and STATE_PRICE_TABLE: same-state safe environment, full field conventions, exact transport setup, graph profiles and complete existing error ledger. It is inherited only with SUBMITTED_STATEMENT's scoped W1/W2 premises and public P1-P5/conditional-diagnostic review.
* W3 author002 PROOF (SHA256 b6f1ec81cbb19a038714cca5707633eda0fcb3412deee4078e0b1a4cdbee6e93), (19)-(21): baseline transport and cost rows being improved. Neither old nor new unit-weight payment is asserted.
* W2 PROOF (SHA256 18183d6d3930aaee81978f1e74f94d636f3ef72270e04b6e1d4be54c6b678327), sections0-2: complete physical weak form, unit-load differentiation and exact Y/FF4 kernel convention. Initial endpoint existence is inherited, not reconstructed.
* Repaired N37 supplied public original, SHA256 68ba416df145da62a8808c38c7031c6660c803a2226d759150f14049396d7fbe, sections5,6a-6b,7: checked normal sign, outgoing/incoming bilinear transpose and complete kernel conventions. Its historical fact label is not a project predecessor. The quantitative bound (14) is proved by comparison and does not need an imported full-symbol norm.
* Supplied 9c original, SHA256 80d6ae03e5d0ed33ef97d6c447609e5246f2d583b1791d06ee870d7d6c5c1736, Part I.1 and II.1-II.2, II.4: directly checked the unchanged physical load, scalar normal transport, finite coefficient orders and collar induction. Only those analytic interfaces are consumed; its unrelated generic-exclusion conclusion is not used or promoted.
* Shen13, arXiv:1308.6226v1, Theorem1.1 and its section4 proof: only for the bounded Laplace comparison, with definitions and migration given above. This is a new external dependency requiring checking in the authorized review. Exact source bytes/reading cursor are recorded.

Review has NOT been launched because tasks/WORKER_COMMON.md and control/EVIDENCE_SCOPE.md reserve the sole review slot through main. Historical native registration remains BLOCKED, unchanged. No computation, numerical PDE solve, extra illumination, source reselection, Goal call or subagent launch was performed.
