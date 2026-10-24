# W3 author candidate: actual renewal, homogeneous realization, and the unpaid block budget

RH_MODE = RETHLAS_ONLY. History visibility: the exact local W3 task and staged public corpus. Author derivation for independent review; no verification service, numerical certificate, formal proof, or native acceptance is claimed.

输入始终是 W2 的实际新端点 D0，外体 B、原 k,d、系数一的平面波及 W1 的有限 n、正 h 全部冻结。本稿证明：在这个端点重新建立完整控制价格；残差齐次载波在任意指定有限阶小预算下有真实非空窗口；并能在同一固定环境中构造一条全阶尾费用可和的严格下降轨道。最后一项不保证残差趋零。固定推进量的窗口、减半块的实际进入及其累计价格尚未付清。

最危险的量是实际归一化强响应，而不只是绝对强范数。我们得到其前向递推，并另行建立更强观察控制的线性型递推；后者仍须支付上游强范数比。第一未证不等式是 §8 的实际累计推进式 (8.4)。没有反例或实际费用下界证明它不可能成立。

## 0. Assumptions, conventions, and dependency boundary

Denote the frozen W1 output by D−, its residual by R−, and the W2 update by (rho−, tau−). Set D0=Psi_(rho−)(D−), exactly the W2 selector endpoint. Symbols n,h in the historical initial construction are never selected again. All subsequent fields solve the complete own-exterior Dirichlet problem for p=exp(ik d·x), coefficient one. All material remains inside radius 44/k. Norms X,Y=Y+ and complete FF4 are exactly those in data/W3.md. Material normals point into fluid. A boundary datum is a scalar; physical integration uses dS. Every assertion involving this seed is relative to W1's explicit initial-source existence interface and W2's conditional finite theorem. Reusing these does not revalidate the full six-root/source history.

The carrying local sources are W1 §§4–10, W2 §§1–9, repaired N37 §§1–8, a29 quantitative proof §§4–8 and optical §2, ac6's five predicates and full variation/geometry interfaces, affc's actual charts and cost ledger, and 9c incorporated I.0–2 and II.1–5. Exact hashes and personal ranges are in DEPENDENCIES.json and PERSONAL_READING.json. Historical verdict labels are not premises. No theorem about a different seed is substituted.

Inherited analytic calculus, used only through the read N37 construction: for compactly localized smooth scalar classical (1,0) symbols on a smooth surface, order m operators map H^s to H^(s−m); properly supported symbols compose by sum over alpha of (1/i)^|alpha| partial_xi^alpha a partial_x^alpha b/alpha!, with remainder of order m+n−J after |alpha|<J; elliptic scalar symbols have a parametrix modulo smooth kernels; this calculus and principal cotangent symbol are invariant under smooth charts, and off-diagonal kernels are smooth. Sources: paper_id Grubb-dist7n, Theorems 7.5, 7.13(1),(3), 7.18(1), Corollary 7.19(1); paper_id Taylor-psidolect, I.8 (8.1)–(8.2), I.1 (1.21)–(1.24). Taylor-dton §2.2 (2.2.1)–(2.2.9) supplies the smooth Laplace layer construction; N37 derives the different exterior Helmholtz signs and global smoothing correction. None has an arXiv identifier in the supplied record. Their PDFs were not personally reread here. No resonant single-layer inverse is assumed. These exact analytic inputs remain inherited dependencies, not newly verified external results.

## 1. A fixed safe environment at the actual endpoint

### 1.1 Both complete inverses

Let Gamma0=partial D0. For a=45,56, use O_a=B_(a/k) minus closure D0 and V_a={u in H1(O_a):u|Gamma0=0}. The complete outgoing form is

    A_a^+(u,z)=integral(grad u.grad conj(z)−k²u conj(z))
                 −<Lambda_a^+ Tr u,Tr z>.

Every multiplier of Lambda_a^+ is k(h_l^(1))'(a)/h_l^(1)(a), l≥0. Its imaginary part is 1/[k(a/k)²|h_l^(1)(a)|²]>0; its difference from −(l+1)/(a/k) is O((l+1)^−1). Comparison with the real coercive gradient/positive sphere-trace form makes A Fredholm of index zero: the mass and sphere difference are compact. The truncated fluid is connected, since exterior excursions can be replaced in the free annulus. Imaginary energy annihilates all trace coefficients of a kernel element; full sphere extension and continuation in the actual connected fluid kill the kernel. Thus

    M45=||(A_45^+)^−1||<infinity,
    M56=||(A_56^−)^−1||<infinity.                         (1.1)

Conjugation gives the incoming form and its inverse at 56. M56 is defined and justified on D0 itself; it is NOT inferred from M45 or W2's radius45 Neumann estimate. Equality of incoming and outgoing inverse norms is used only at the SAME radius under conjugation. Hidden fluid, all channels and resonances are retained.

Choose a fixed compact ambient support K inside B and radius44, a complete tube of Gamma0, marked q disks, protected sets and channel cores. For a smooth ambient b supported in K set Phi=I+b, F=I+Db, j=det F, C=j F^−1F^−T. On each O_a the pulled form replaces the metric and mass by C,j, leaves every sphere mode, and leaves the original load fixed. Matrix differentiation gives forward constants c45,c56 with ||A_a(b)−A_a(0)||≤c_a||b||C1. Choose a positive ambient radius b_safe so

    ||Db||≤1/16,   M45 c45 b_safe≤1/4,
    M56 c56 b_safe≤1/4.                                  (1.2)

Further shrink it by the actual gap, radius44 clearance, reach, marked tubes, q tests and protected-set slacks specified below. This only creates a neighborhood of D0, not a new physical starting state. Both pulled inverses in this neighborhood are ≤4M_a/3. Reference/physical norm conversions are separately charged by F and Phi^−1.

### 1.2 Actual conormal, density, charts and corridors

Fixed complete fluid collars and the flattened Dirichlet estimate

    ||u||H4(W_i)≤C4(||L_b u||H2(W_(i+1))+||u||H1(O45))

have constants determined by ellipticity, W3,infinity coefficient bounds, atlas and separations. Tangential difference quotients followed by solving the equation for the highest normal derivative prove this estimate, including the complex-valued case componentwise. The difference equation L_b(u_b−u0)=−(L_b−L0)u0 and the full weak resolvent bound give a forward Cq with

    ||q_b composed Phi−q0||C1≤Cq||b||C6.                  (1.3)

The exact transforms are

    nu_b composed Phi=F^−T nu0/a,   a=|F^−T nu0|,
    q_b composed Phi=a partial_nu0 u_b,
    dS_b composed Phi=J dS0,       J=j a.                 (1.4)

The area determinant is not a scalar conormal factor. For higher fixed m, the same collar induction uses H^(m+4), coefficients through m+3 and sufficiently many displacement derivatives (C^(m+6) is a conservative input). It supplies explicit finite product/elliptic/trace bounds, not a uniform all-order assertion on a C6 ball.

D0 has strict positive zero/chart/support margins by W2 §5. Choose b_safe so Cq b_safe is below one quarter of each REMAINING marked threshold, below one quarter of the minimum of |q0| on an expanded support annulus, and below the derivative threshold for a smaller common q-image disk. The contraction x↦x−A^−1 Q_b(x), with A the reference real q derivative, then yields the moving actual zero; its singular value stays positive. The inverse identity q_b(x_b(z))=z gives every higher derivative by a finite partition recursion. Density m_b(z)=|partial_1 x_b cross partial_2 x_b| and its reciprocal are computed in that new chart.

For the complete reference reach r0, if d1=||Db|| and d2=||D²b||, the quadratic normal-chord estimate gives

    reach(Phi Gamma0)≥r0(1−d1)²/(1+d1+r0 d2).             (1.5)

Require d1≤1/16 and r0 d2≤1/16 once in the FIXED environment. Channels retain ≥15/16 of their D0 core clearances; gap≥gap0−||b||C0. Choose all these bounds with strict room inside the original ac6 thresholds, which W2 met strictly. This is not a product of fresh per-step fractions.

Choose W1-type wall-crossing balls and finite actual-fluid corridors at D0 from the new patch to a collar of sphere47, all with positive clearance from every wall and sphere48. Record the whole finite cover, its minimum clearance c_path, radii and maximum number J of square-root steps. Make b_safe smaller than a fixed fraction of c_path. The fixed downstream fluid balls then remain fluid. The initial cap and material/fluid subballs can be shifted inside their smaller margins as x_b(Q0) changes; choose a finite local cover with a fixed step bound in advance. Their radii can be reduced once before the neighborhood is frozen. Consequently one common finite J and beta=2^(−J−1)>0 work throughout this environment. Propagation constants still depend on the stated field/chart norms. No artificial repeated re-routing sends beta to zero.

### 1.3 How composition is paid

All maps are measured in physical R³, with fixed support K. For a current graph rho(u), let H_n be its tubular extension and Psi_u=I+H_n(rho(u)). Its Eulerian velocity is v_u=partial_u H_n(rho(u)) composed Psi_u^−1. Define the actual per-step debit

    c_(n,m)=integral_0^1 ||v_u||C^m(R³) du.               (1.6)

This is a fixed ambient norm. If E_(n,m) is the current extension bound, ||rho||C^m≤G_m≤1 and E_(n,1)G1≤1/16, differentiation of Psi composed Xi=I gives

    I1≤16/15,
    I_m≤(16/15) sum_(partitions pi, |pi|≥2)
                 E_(n,|pi|)G_|pi| product_(Q in pi) I_|Q|.

Chain and product rules then give a finite known D_(n,m) with c_(n,m)≤D_(n,m) max_(i≤m)G_i, after imposing max E_(n,i)G_i≤1 if needed. D is computed from current charts and inverse lower bounds before N. It is not a successful-update price.

For the concatenated ambient flow, B1≤exp(integral||Dv||). At order m≥2 its equation is

    D^m Phi'=Dv(Phi)D^m Phi
       +sum_(|pi|≥2) D^|pi|v(Phi)[D^|Q1|Phi,...].          (1.7)

Gronwall and induction bound both flow and inverse by the integrals (1.6). Inverse time flow has the same bounds. In particular, sufficiently small total integral of ||v||C6 makes ||Phi−I||C6<b_safe. Define a positive budget b_flow by the finite order-six recursion (1.7) so this implication holds, and include gap/protection displacement margins. All fixed-order Cauchy tails follow by integrating the same equation over tails. Normal, area and regraph estimates use (1.4), (1.5), and the finite inverse recursion. This pays path, composition, inverse and regraph costs, not just a sum of unrelated graph norms.

## 2. Renewed optical projection and an honest initial strong ratio

Write gamma=k/(16pi²), w=V/v, cV=||V||Y/(2v). B,V,W=Obs E_B(iq_B), m_B and C_W≥||W||Y stay fixed. W1 paid e− C_W/m_B≤1/(512gamma), and W2 gives 0<e0≤e−. At any later descending endpoint e≤e0 the complete Green/FF4 identity gives

    ell_D(R)=gamma||F_R||²,
    (ell_D−ell_B)(Z)=2gamma Re integral F_Z conj(F_R),
    ell_B(W)=m_B,  ell_B(V)=0.

For T=eV/(2v), Z=R−T,

    |ell_D(Z)|≤2gamma e²,  ell_D(W)≥m_B/2,
    lambda=ell_D(Z)/ell_D(W),  Zc=Z−lambda W,
    ell_D(Zc)=0,  ||Z−Zc||Y≤4gamma e² C_W/m_B≤e/128.
    LZ:=||Zc||Y/e≤L+cV+1/128,  L=||R||Y/e.              (2.1)

This uses the Y norm of W directly. All targets are homogeneous outgoing outside radius44; no continuation through B is used.

To pay L0, let K− be W1's effective control on D−. Its actual normalized strong response kappa−=||K−||Y/e− is finite. For a forward bound define F_(−,4) for the full map K−:H4_pair→Y by its separated physical kernels, Cauchy–Schwarz in physical dS, and the supported q and 1/q bounds. W1's H4 smoothing estimate gives

    kappa−≤F_(−,4) C_(mol,4,−) Bhat−.

W2 proves R0=R−+tau− K−+epsilon− with ||epsilon−||Y≤tau− e−/128, and e0≥(1−49tau−/32)e−. Therefore

    L0≤[Lbar_(R,W1)+tau−(kappa−+1/128)]
                                      /(1−49tau−/32).     (2.2)

This is a new, possibly much larger finite bound. It is not Lbar_(R,W1) inherited without proof. Alternatively the radius45 full inverse directly bounds ||R0||Y, divided by its actual positive e0. Both are legal forward quantities.

## 3. New actual controls and their prices

At the current actual D use its actual q chart, W1's nested squares Q0 compactly inside Q1 compactly inside Q2 in the fixed nonzero annulus, and physical density m. Let Vc be the real physical H4_0(Q1) pair space with integral r dS=0. Define

    K_D(phi,r)=Obs[E_D^+(q phi)+(i/4)E_D^+(r/conj(q))].

For xi in the real X dual, pull it through the complete sphere48 outgoing map. The source psi on sphere48 has H^−1/2 norm≤Cobs48||xi||. Solve the ENTIRE incoming source problem using M56(D), with zero wall trace, source −psi delta_S48 and jump [partial_r v]=−psi. Its H1 cost is C_v=M56 Ctr48 Cobs48. The source-free complete collar H6 estimate and normal trace give ||a_xi||H4≤C_a C_v||xi||.

The exact Green pairing is

    xi K(phi,r)=integral phi Re(q conj(a_xi))
                     +(1/4) integral r Im(a_xi/q).

For chi=1 on Q0, set A=Re(q conj(a)), Bq=Im(a/q), c=(integral chi Bq)/(integral chi). The tests chi A and chi(Bq−c) are physical H4 tests, the latter exactly mean zero. Finite Leibniz bounds define Ctest using q,1/q,m,1/m through the required orders and C_a C_v. If Lambda=||xi|| and t=||K*xi||, they imply

    ||a−icq||L2(Q0)≤C0 Lambda^(1/2)t^(1/2),
    ||a−icq||L2(Q0)≤D0 Lambda.                            (3.1)

Zero-extend y=v−icU_D across the one wall cap; its source is (a−icq)delta_Gamma. The small auxiliary ball solve has norm Csol Ccap, by k r<1/4 coercivity. Subtract it, apply the harmonic lift exp(kt)y in four dimensions and the radius r,2r,4r square-root inequality, then add the small ball solve back. Along the fixed finite corridors, record the recursion D_(j+1)=C_j sqrt(A_j D_j), alpha_(j+1)=alpha_j/2. Radius conversions, lift additions using the second (3.1), and the final collar energy estimate give Cprop and

    ||y||H1(near S47)≤Cprop C0^(2^−J)
                                    Lambda^(1−beta)t^beta.

Pair Zc on sphere47; its traces are bounded by C_Z||Zc||Y. The optical term c ell_D(Zc) vanishes. With C_Q=max(1,C_Z C_y Cprop C0^(2^−J)),

    |xi Zc|≤C_Q||Zc||Y ||xi||^(1−beta)||K*xi||^beta.       (3.2)

The zero-dual and zero-defect cases follow by continuation, without division. This reconstructs W1/a29 on the new D, including its distinct incoming inverse.

Real Hilbert separation of K's compact H4-ball image plus the closed X-error ball, followed by physical-density smoothing

    phi_sigma=rho_sigma*phi,
    r_sigma=m^−1[rho_sigma*(m r)],

gives one real smooth pair for target −Zc with error e/64 and

    Bhat=(C_Q LZ)^(1/beta) 128^(1/beta−1),
    sigma=min(sigma0,1/(128 Csm Bhat)),
    ||(phi,r)||H4/e≤Cmol4 Bhat,
    P_m:=(||phi||Cm+||r||Cm)/e
                    ≤Cmol,m Bhat sigma^(−m−1).            (3.3)

Here Csm is the first-source-derivative bound of the X-valued coordinate kernels m q Obs P and i Obs P/(4conj(q)), times the L1/H4 comparison and first moment of the mollifier. Cmol,m follows from ||partial^a rho_sigma||L2=sigma^(−|a|−1)||partial^a rho||L2 and density/chart differentiation. In particular P2 also has the sharper H4-to-C2 bound Cemb Cmol4 Bhat. These constants and sigma0 precede target selection. Both controls are supported on the actual Q2, and integral r dS=0 exactly. Together with (2.1),

    ||R+K(phi,r)−T||X≤3e/128.                             (3.4)

The full output has the useful bound

    kappa:=||K(phi,r)||Y/e≤F4 Cmol4 Bhat.                 (3.5)

F4 is defined by the actual full separated Y kernels as in §2. Thus the strong RESPONSE price need only use the H4 profile estimate, rather than the cruder C^m mollifier bound. This removes an unnecessary extra power, but still allows (L+cV+1/128)^(1/beta) growth.

## 4. Exact residual homogeneity, including the cone margin

For e>0 put phi=e phibar, r=e rbar. At this same D build N37's tensors in z=q=R exp(i theta), dS=m R dR dtheta. Let Jq=Im(conj(q)grad q), b=m^−1 partial_theta,

    S0=(b tensor b)/(b.Jq)+I−Jq tensor Jq/|Jq|²,
    Kbase=chi² S0,   div(Kbase Jq)=0.

For f=mR rbar, A(theta)=integral_a0^b0 f ds and B(theta)=integral_0^theta A, the physical mean zero makes B periodic. With integral eta0=1,

    V^R=(mR)^−1 integral_a0^R[f(s,theta)−eta0(s)A(theta)]ds,
    V^theta=(mR)^−1 eta0(R)B(theta),
    L_rbar=(V tensor Jq+Jq tensor V)/|Jq|²
                         −(V.Jq)Jq tensor Jq/|Jq|^4.

Then div(L_rbar Jq)=rbar, with support and all derivative costs from this explicit finite integral/product formula. N37's finite positive basis of rank-one tensors on a finite cover supplies a cone threshold d_cone>0. Choose

    lambdabar=1+2||rbar||C0/d_cone,
    Kbar_minus=lambdabar Kbase−L_rbar,
    K_minus=e Kbar_minus.                                (4.1)

The coefficients representing S0−L_(rbar/lambdabar) have a FIXED positive lower margin on each covered patch; ||rbar/lambdabar||C0<d_cone/2. With a squared partition, amplitudes are sqrt(lambdabar) chi zeta sqrt(c_j). For m≥1 their derivative prices are obtained from

    D^m sqrt(c)=sum_(partitions pi)
       [product_(l=0)^(|pi|−1)(1/2−l)]
          c^(1/2−|pi|) product_(Q in pi) D^|Q|c.          (4.2)

The margin pays negative powers; c's derivatives use the recorded chart, metric and P_m. The fixed chi factor supplies smooth zero extension. Scale the finitely many covectors successively so later minimum gradient exceeds twice every earlier maximum, multiplying corresponding amplitudes by the square root of that scale. Phase count, all pairwise sum/difference separations, and every derivative cost are now fixed before N.

Write hbar_N=sum abar_j cos(N theta_j) and use the SAME complete outgoing DtN:

    gbar_N=H hbar_N²+2hbar_N Re[Lambda_D(q hbar_N)/q].

Linearity of Lambda and the full quadratic formula imply exactly

    h_N=sqrt(e) hbar_N,  g_N=e gbar_N,
    div(K_minus Jq)=−e rbar=−r.                           (4.3)

This proves homogeneity; it does not delete the positive background's 1+. The background is built for rbar and then scaled in its entirety. If r=0, use the ordinary branch and omit all carriers.

## 5. Full finite response and all paid errors

At this actual state use W2's complete analytic graph ball: M_j bounds the first three response derivatives into Y in C1 directions throughout the ball. Explicitly, with K0=2M45, fixed original load norm Pload, coefficient derivative bounds L_i and sphere45-to-Y norm Cobs,

    M2=Cobs Pload(2K0³ L1²+K0² L2),
    M3=Cobs Pload(6K0⁴ L1³+6K0³ L1 L2+K0² L3).           (5.1)

These follow by differentiating A^−1; no compactness of a bounded function ball is used. For the full physical-area Poisson kernel, outgoing transpose reciprocity gives k_x=partial_nu Phi(x−.)−Lambda_D[Phi(x−.)] and k_infty=partial_nu exp(−ik omega·.)−Lambda_D[exp(−ik omega·.)], without an extra 4pi in FF4. All observation derivatives through two are taken before Lambda. Source C^L kernel bounds use H^(L+3)→H^(L+2) DtN norms, normal/atlas derivatives and Sobolev embedding. For each chosen L define C_leak,L by the L-fold constant-covector integration-by-parts derivative integrals of m k_I q abar_j, over every volume/angular observation index I. These are finite costs, different for each L.

N37's actual outgoing identity Lambda=Lreal+iKsm, with principal symbol −|xi| and smoothing imaginary part, and its full commutator calculation give

    ||Wbar_N||Y≤C_leak,L N^−L,
    ||N Zbar_N+(i/2)Obs E_D(rbar/conj(q))||Y≤Cosc/N,
    ||hbar_N||Cm≤A_h,m N^m,
    ||gbar_N||Cm≤A_g,m N^(m+3).                           (5.2)

Here Zbar=DO(0)gbar+D²O(0)[hbar,hbar]. The exact boundary data are 2i hbar Im(conj(q)Lambda(q hbar))/conj(q). Every cross carrier is in this expression and in gbar. The finite test constant uses the actual C8 observation tests k_I/conj(q), all finite symbol seminorms specified in N37 6c–6e, the separated/smoothing input derivatives, and phase separations. Thus (5.2) is in the present Y, not N37's differently named sup space. A_g,m uses amplitude/phase/q through m+3, reciprocal and H through m, and the corresponding full DtN bounds.

Take delta>0, N≥N0, tau=delta²/(eN),

    rho_p=delta hbar_N+(delta²/2)gbar_N,
    rho=rho_p+tau e phibar,
    G_m=A_h,m delta N^m+(A_g,m/2)delta²N^(m+3)
                                      +(delta²/N) P_m.   (5.3)

The last P_m may overbound ||phibar||Cm. Require delta N³≤1 and every straight/mixed segment to remain in the analytic ball. With a_h=A_h,1, a_g=A_g,1, the complete third-order error before ordinary mixing is

    (M2/2)a_h a_g delta³N^5+(M2/8)a_g² delta^4N^8
                 +(M3/6)(a_h delta N+a_g delta²N^4/2)^3
       ≤Cnl delta³N^5,
    Cnl=M2(a_h a_g/2+a_g²/8)+(M3/6)(a_h+a_g/2)^3.

The whole-ball Hessian bound pays ordinary/oscillatory mixing by

    M2 (tau e)[P1 G_p,1+(tau e)P1²/2],
    G_p,1=a_h delta N+(a_g/2)delta²N^4.

Consequently O(rho)=−tau K(phi,r)+E, with the full finite error

    ||E||Y/(tau e) ≤ C_leak,L N^(1−L)/delta
            + Cosc/(2N) + Cnl delta N^6
            + M2 P1[a_h delta N+(a_g/2)delta²N^4
                                           +delta²P1/(2N)]. (5.4)

This includes linear leakage, outgoing second order, all cross carriers, ordinary square and mixed terms and the whole graph-ball remainder. On rho(u)=u delta hbar+u²delta²gbar/2+u²tau e phibar, the SAME upper bound times tau e is an absolute uniform error; it is not divided by u². G_m bounds the whole path, and its derivative integral is ≤2G_m. Shrinking geometry also pays residual path slacks by W2's absolute variation argument.

## 6. A genuinely nonempty joint window at every actual finite stage

Fix any finite s≥6, arbitrary positive budgets for ambient orders ≤s and positive residual/path reserve. These data are specified BEFORE N. Let p=s+1, L=p+2, a=1/2 and

    delta=a N^−p, tau=a²/(e N^(2p+1)).                    (6.1)

Define

    C_err=C_leak,L/a+Cosc/2+Cnl a
        +M2 P1(a_h a+a_g a²/2+a²P1/2),
    C_geo,m=A_h,m a+(A_g,m/2)a²+a²P_m.

For N≥1, (5.4)≤C_err/N and G_m≤C_geo,m/N for all m≤s: the exponents are m−p≤−1, m+3−2p≤−1, and −2p−1≤−1. Also delta N³≤1. Let eta_m>0 be graph thresholds which, through §1.3's known extension/chain constants, pay the requested ambient debits and the graph-ball/geometry margins. Let tau_cap≤1/4 also pay the current absolute residual/path slack. Then the explicit selector

    N=1+ceil max{N0,1,128 C_err,
                 max_(m≤s) C_geo,m/eta_m,
                 [a²/(e tau_cap)]^(1/(2p+1))}             (6.2)

is finite and satisfies ALL these conditions simultaneously. No geometric or response scan is used. No small-e assumption is needed for this result. The entire true path is legal and its endpoint satisfies

    (1−49tau/32)e ≤ e_new ≤ (1−15tau/32)e,  tau>0.         (6.3)

For r=0 take rho=tau e phibar and use a finite positive minimum imposing tau≤tau_cap, tau e P_s≤the graph budget and (M2/2)tau e P1²≤1/128. There is no division by zero; replace vanishing denominators by max(1,denominator). The same conclusion follows.

At the actual W2 endpoint every hypothesis of §§1–6 holds relative to the frozen historical inputs. In particular (6.2) proves entry into the finite positive-step construction, NOT entry into a residual-halving block.

## 7. Actual strong-price recurrence; correlated alternative

For each realized step let kappa_n=||K_n||Y/e_n, bounded by (3.5), and let epsilon_n be its actual realization error divided by tau_n e_n, of norm≤1/128 in Y. Then

    L_(n+1) ≤ [L_n+tau_n(kappa_n+1/128)]
                                       /(1−49tau_n/32),  (7.1)
    Bhat_(n+1) ≤ [C_Q,n+1 (L_(n+1)+cV+1/128)]^(1/beta)
                                                  128^(1/beta−1).

The actual next geometric/kernel constants are rebuilt from Phi_(n+1), q_(n+1), density, both inverses and fixed corridor recursion. This is an honest forward recurrence, with all higher-order inputs retained in the table. Replacing it by a superlinear ODE majorant and finding finite majorant blow-up proves nothing about the physical sequence.

There is an actual correlation identity beyond the triangle bound. Put u=R/e, k=K/e, z=(R_new−R−tau K)/e. Then

    L_new² = [L²+2tau(R/e,K/e)_Y+tau² kappa²
                   +2(R/e+tau K/e,z)_Y+||z||Y²]
                                             /||u+tau k+z||X². (7.2)

The mixed Y pairing is not controlled by X-accuracy. No favorable sign is assumed.

For a useful paid transport comparison, scalar phi transports by phi_Phi composed Phi=phi; mean-zero r transports by r_Phi composed Phi=r/J. From (1.3)–(1.4), supported reciprocal differentiation and the trace lift,

    ||K_(Phi D)(phi_Phi,r_Phi)−K_D(phi,r)||Y
        ≤C_K ||Phi−I||C6 ||(phi,r)||H4.                   (7.3)

C_K is obtained from the complete inverse resolvent difference, the H1/2 difference of q phi+i r/(4J conj(q)), and the fixed sphere observation map; its factors are the inverse, coefficient Lipschitz, lift, supported q reciprocal and density bounds. This permits correlated control reuse within a paid neighborhood. It does not supply arbitrary new targets: over a block, an accumulated residual defect remains. For example if K0 is reused via this transport at times tau_i, then

    ||R_M−R_0−(sum tau_i)K0||Y
      ≤C_K ||(phi0,r0)||H4 sum tau_i ||Phi_i−I||C6
                                    +sum ||E_i||Y.       (7.4)

This avoids repeatedly paying the worst power of L for this restricted comparison, but its right side and total geometry still need a finite progress budget. We do not silently identify the transported pair with a newly target-accurate W1 pair.

## 8. Fixed progress, actual entry, and the first unproved inequality

For a prescribed tau=t>0, delta=sqrt(t e N). Then the main three relative terms in (5.4) become

    C_leak,L (t e)^−1/2 N^(1/2−L),
    Cosc/(2N),
    Cnl sqrt(t e) N^(13/2).                              (8.1)

The full mixed terms are M2 P1[a_h sqrt(t e)N^(3/2)+(a_g/2)t e N^5+(t e/2)P1]. The mth graph price is

    G_m=A_h,m sqrt(t e)N^(m+1/2)
              +(A_g,m/2)t e N^(m+4)+t e P_m.             (8.2)

PARAMETER_WINDOW.md gives one exact sufficient interval [N_min,N_max] including every term. Its integer nonemptiness, ordinary cost, graph-ball and path eligibility inequalities are an explicit finite, forward-checkable condition. They have NOT been derived at e=e0 with the actual prices. They are not known to fail there either. Smaller t always restores the finite window of §6, but destroys any automatic uniform progress guarantee.

If t=1/4 were paid for six successive actual updates in a single safe budget, then (113/128)^6<1/2 gives a finite halving block. This is a conditional implication, not a verified six-step window on D0. More generally, for (6.3) a sufficient block certificate is

    sum_(n<M) tau_n ≥ Hstar=(32/15)log 2.                (8.3)

The FIRST OPEN ARROW for the proposed forward safe trajectory is

    exists finite M: sum_(n<M) tau_n ≥ Hstar,
                     with all prescribed debits paid.         (8.4)

Here tau_n=a²/[e_n N_n^(2p_n+1)] on the carrier branch; on the r_n=0 branch it is the positive ordinary-step selector in §6. The first-open condition concerns these actual selected advances in both cases.

All quantities here are the generated actual states and the forward selectors, not an abstract bad sequence. We have no proof of (8.4) and no counterexample to it. If another permissible schedule gives a block it must also pay its actual entry and all later budgets. No finite starting prefix reducing e enough has been proved in this job.

## 9. A same-trajectory smooth safety theorem, without a zero-residual conclusion

This gives an unconditional geometric/cost part of the linkage relative to the frozen inputs, with a precisely limited conclusion. Fix b_flow from §1. Choose positive b_n=b_flow 2^(−n−3) and s_n=n+6. At actual D_n, before profile selection define all current forward quantities. If e_n=0 stop. Otherwise use §§2–6 and choose the finite N_n by (6.2), additionally paying c_(n,m)≤b_n for every m≤s_n and all current path slacks. Use a deterministic tie-breaking rule for the Hilbert control choice if desired: the unique minimum H4 norm element of the closed convex feasible set exists; it lies inside the explicit priced ball, then apply the fixed mollifier. This is a target selection, not an inverse-price definition.

Induction proves every finite endpoint is the same actual physical trajectory, keeps B fixed and all safe margins, and has e_(n+1)<e_n with e_(n+1)>0. The total C6 velocity integral is <b_flow, so the cumulative map stays in the D0 environment. The full radius45 and radius56 bounds, uniform positive reach/channel/gap, moving actual zeros and nonzero supports therefore persist relative to D0. Original ac6 reserves depending on e improve at endpoints; angle stays above its fixed threshold by the W3 angle inequality, while full paths use their separately paid slacks.

For every fixed m, after n≥max(0,m−6), c_(n,m)≤b_n, hence the tail is summable. Earlier finitely many steps have finite all-order cost. Formula (1.7) proves that the complete maps and inverses converge in every fixed C^m. Their limits are inverse smooth diffeomorphisms because the C1 bounds are uniformly strict. The true limiting body D_infinity is legal, distinct from B, smoothly embedded and uniformly separated, and retains actual q-zero/support margins. Strong collar estimates and full inverse stability give convergence of the physical fields/conormals. In particular

    e_n decreases to e_infinity≥0,
    R_n→Obs(U_B−U_(D_infinity)) in Y.                     (9.1)

Nothing here proves e_infinity=0. Indeed the exact logarithmic comparison in the task makes that equivalent, for this trajectory, to sum tau_n=infinity. The prescribed small debits can force enormous N_n. This construction separates a paid same-trajectory smooth limit from the unpaid residual limit; it is not W3 A–D. It does not use a future-success envelope or rechoose a prefix for higher derivatives.

If e_infinity>0, the limiting actual state itself satisfies the finite positive-step hypotheses: its optical and angle reserves survive, both full inverses and conormal margins persist, and its normalized strong norms are finite. One can choose a fresh finite cover/profile there and obtain another positive step. Thus a possible plateau of the summably budgeted construction is not proved stationary or uncontrollable. This observation still gives no bound on the total travel needed for a half block.

As a physical sanity check, any halving path confined to a fixed complete analytic neighborhood satisfies

    e_start/2≤||R_end−R_start||X
       ≤Mamb integral ||v||C1,                            (9.2)

where Mamb is the full weak-inverse/observation derivative constant for ambient directions in that neighborhood. Thus positive e cannot be halved within every arbitrarily small budget. This genuine necessary lower bound is not an obstruction for the actual available budget; their comparison remains unpaid.

## 10. Materially different attack: control the strong observation error itself

Set Y2=H²({45.5/k<|x|<54.5/k}) direct-sum H²(S²). This is a NEW space, not identified with Y. The complete radius45 extension maps into Y2 with positive gap 0.5/k; define Cobs2 by its differentiated full kernels. Define C_W2≥||W||Y2 and C_V2≥||V||Y2 by B's own full trace-lift/weak-inverse construction. They are finite but the W1 smallness inequality involving C_W is not asserted with C_W2.

To approximate in Y, move the adjoint source sphere to 45.75/k and the target pairing sphere to 45.625/k. Use, for example, propagation and trace collars with dimensionless radii (45.56,45.69) and (45.59,45.66). They lie below the source sphere and inside the Y2 annulus. The full outgoing sphere45.75-to-Y norm has gap0.25/k. The full incoming inverse is still the separately paid M56; the source trace norm at45.75 and all new collar trace constants are recorded. Rebuild the initial cap/corridors with these endpoints and positive margins, fixing J2 and beta2. The complete physical-area dual tests and square-root recursion of §3 then prove

    |xi Zc|≤C_Q2 ||Zc||Y2 ||xi||Y*^(1−beta2)
                                      ||K_Y*xi||^beta2.  (10.1)

No incoming volume-source regularity is assumed for an arbitrary Y dual: it is first pulled through the sphere map exactly as in §3. No new physical illumination is introduced. Optical compatibility is unchanged. The projected target has the paid bound

    ||Zc||Y2/e≤L2+C_V2/(2v)+4gamma e C_W2/m_B,
    L2=||R||Y2/e.                                       (10.2)

The correction is ≤e/128 in Y by the original C_W reserve; (10.2) only asserts its separately priced Y2 size. Separation and smoothing with Y-valued kernels, tolerance e/64, now give

    ||R+K−T||Y≤3e/128,
    Bhat2=[C_Q2 (L2+C_V2/(2v)+4gamma e C_W2/m_B)]^(1/beta2)
                                                128^(1/beta2−1). (10.3)

All finite realization estimates use these new profiles and their paid constants. Hence

    R_new=(1−tau)R+tau e V/(2v)+epsilon,
    ||epsilon||Y≤tau e/32,
    L_new≤[(1−tau)L+tau(cV+1/32)]/(1−49tau/32).           (10.4)

This is an actual improvement: L has a linear-type recurrence, with no kappa(L) term. It holds at D0 for a finite positive step because L2(D0)<infinity from the complete radius45 solver. But the control PRICE depends on L2, and (10.4) does not bound L2. A Y estimate cannot be upgraded inward to Y2. Applying the same idea to Y2 would require another separately paid inner source sphere, target collar, optical norm and normalized upstream observation. We do not claim an infinite hierarchy closes. Thus this attack removes the suspected particular superlinear L majorant without proving the required block price relation.

There is also a useful one-graph conditional block test that avoids assuming control prices persist over six updates. On a single state use Tquarter=eV/(4v), repeat projection/selection (the optical bound improves), and set tau=1 in (5.3)–(5.4). If the resulting actual fixed-progress window and geometry conditions are paid, then

    7e/32≤||R_new||X≤9e/32<e/2.                          (10.5)

Indeed the ideal target has norm e/4 and total X error≤e/32. This is a one-update halving block conditional on the explicit window, with no new starting body. Full path positivity/angle, if required, follow by the same direct absolute estimates only when their additional slacks are paid; (10.5) by itself claims legal geometry and endpoint residual. Neither this window nor those optional full-path ac6 slacks are certified at actual D0. It does not replace the original T in the primary mechanism.

## 11. Strongest local conclusion and proof status

Relative to the explicitly scoped W1/W2 initial witness and read full-operator interfaces, the actual D0 admits renewed compatible controls with the prices (2.2), (3.3), (3.5), exact homogeneous carriers, the full finite error (5.4), and a nonempty joint window for a positive actual decrease at every prescribed finite smooth order. The same forward construction can pay a single fixed trajectory's complete ambient all-order tails and strict low-order geometry as in §9. Strong-observation control additionally proves (10.1)–(10.4) with its new optical and incoming costs. These are author partial theorems, not independently accepted facts.

The actual state DOES satisfy entry for these finite-step and safe-trajectory partial results. Its entry into the fixed-progress/halving window is UNPROVED, as is any finite prefix paying entry. The original four-part W3 target and CB remain unresolved. The unique first open arrow is (8.4), or a proved replacement delivering a finite halving block within the same remaining geometry budget. No upper-estimate failure is labeled physical impossibility.

Reproduction: verify source hashes, read the intervals listed in PERSONAL_READING.json, construct the actual D0 quantities in §§1–3 without changing n,h, form the finite derivative constants in §§4–5, and substitute in (6.2) or the fixed-progress interval in PARAMETER_WINDOW.md. The only executed computations in this job are source/artifact checks; the existence selectors are mathematical formulas, not numerical scattering or an evaluated geometry. Root retains independent review and publication authority.
