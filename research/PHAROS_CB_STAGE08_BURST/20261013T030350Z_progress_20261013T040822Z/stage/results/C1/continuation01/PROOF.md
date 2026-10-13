# C1 continuation01 — actual-current compact connection and complete source cost

AUTHOR CANDIDATE ONLY. No fact_submit, descendants, native acceptance or review of max36's frozen packet. The old theorem is unchanged in ../PROOF.md and version_snapshot/PROOF.md (SHA256 2b9b0ad2e2eb3e5ebb35bba0eb635846c3f59f45411465359572d4b3c8e51aae). The direct continuation override and LIVE_STAGE.json were actually read: the former wallclock stop is cancelled, with no replacement deadline. This is the same activation/account/model.

The final selected construction is P22--P24, with no phase division. Its complete source upper bound is P25, its paid local O(E_s) connection is P32--P33, and its fully evaluated leading cost is P37--P42. Sections 1--8 retain the complete calculation of the normalized preliminary choice that led to this repair; their epsilon-dependent claims are not assigned to the final current. Both calculations are new author advice. This is a natural mathematical report boundary for main's redirection, not a stop or pause of Stage08.

## 1. Scope and the explicit field-dependent choice

Fix the original coefficient-one plane p=exp(ik d.x), the complete two own exteriors, actual total fields U_j, full own-wall sources q_j=partial_nu_j U_j and common FF4 F at the exact general scope of accepted f8b1ea68664329c2. All statements using the prescribed collar additionally retain its ENTIRE part 6 / 8648267cb5989c98 entrance: exact sheets, actual material sides, strict slope, actual lower jet, full-circle E sector and absence of other walls. This is not a reduction of general CB to that entrance. Equality of the fields is used only on E.

Choose small fixed s>0. Let eta=eta_s be real smooth, 0<=eta<=1, equal to one on a neighborhood of the closed collar Omega_s, supported in the entire exact crossing tube rho<2s. It may be chosen constant in rho near zero and theta-independent. Extend the physical smooth V_loc=-sigma rho partial_rho throughout that tube, and put a_*=a_loc in {1,4}. Choose one fixed real compactly supported kappa, 0<=kappa<=1, equal to one on a ball containing both entire original walls and a neighborhood of supp eta. Thus kappa eta=eta. Neither the ball nor any cutoff is moved to infinity.

On EACH OWN G_j, for epsilon>0 set

    S_j=|U_j|^2, J_j=Im(conjugate(U_j) grad U_j), D_j=S_j+epsilon^2,
    H_j=J_j/(k D_j), c=kappa-eta, b=1-kappa,
    X_j=b d+eta V_loc+c H_j, a=a_* eta,
    C_j=X_j-d=eta(V_loc-d)+(1-eta)kappa(H_j-d).          (P1)

Here c>=0, b+eta+c=1. This is the zero-transverse-cylinder case X_0=d of the earlier connection notation. It directly addresses the COMPACT cost; no axial-end saving is used.

The products with V_loc are extended by zero. For fixed epsilon>0, H_j is smooth on the complete closure of its own fluid. The actual smooth own field admits a smooth extension through its compact smooth wall: in boundary charts extend the smooth function on a half-space, then combine a finite partition of unity and its unchanged exterior restriction. Only a neighborhood of the fixed compact support is needed. Defining H_j there by the same positive denominator and patching inside the material makes C_j a globally smooth compactly supported vector. Its arbitrary material extension enters no own-fluid integral and is not asserted to solve Helmholtz. Thus X_j=d outside a fixed ball and (X_j,a)=(V_loc,a_*) near the entire closed collar. This is an actual lawful multiplier for each j.

The two formulas use their respective actual fields in hidden fluid. They coincide on E, and may differ elsewhere. The same-C polarization formula C1.23 is not applied to these two different own-field coefficients.

## 2. Every coefficient derivative and scalar source term

Suppress j in this section. All derivatives are Euclidean derivatives of the actual field. Define the real symmetric matrix

    G=Im(conjugate(U) Hess U),
    R(v,z)=v tensor z+z tensor v-(v.z)I,
    L(V)=2sym DV-(div V)I.

Then

    partial_i S=2 Re(conjugate(U) partial_i U),
    partial_i J_l=Im(conjugate(partial_i U) partial_l U
                                  +conjugate(U) partial_i partial_l U),
    div J=0,  sym DJ=G,  trace G=0,
    partial_i H_l=(partial_i J_l)/(kD)-J_l partial_i S/(kD^2),
    div H=-J.grad S/(kD^2),
    L(H)=2G/(kD)-R(J,grad S)/(kD^2).                   (P2)

The first term in DJ is antisymmetric after taking its imaginary part, so it drops from sym DJ; it is not silently dropped from DJ. The trace and divergence identities follow from Delta U=-k^2 U. There are no derivatives of an unchosen phase chart.

Since grad b=-grad kappa and grad c=grad kappa-grad eta,

    DX=d tensor grad b+eta DV_loc+V_loc tensor grad eta
                                            +c DH+H tensor grad c,
    M=eta L(V_loc)+a_*eta I+c L(H)
                   -R(d,grad kappa)+R(V_loc,grad eta)+R(H,grad c),
    W=k^2[-d.grad kappa+eta(div V_loc-a_*)+V_loc.grad eta
                        -c J.grad S/(kD^2)+J.grad c/(kD)]
                                                -(a_*/2)Delta eta. (P3)

Thus M=2sym DX+(a-div X)I and W=k^2(div X-a)-Delta a/2 exactly. Equations P2--P3 include all field Hessians, both spatial cutoff derivatives, the full mixed strain and the scalar Laplacian. No divergence-free property is falsely assigned to H.

The compact current identity from the directly proved variable-scalar identity in f8b section 5 is still exact for these field-dependent coefficients: once the actual U fixes the smooth coefficients, it is an ordinary pointwise identity. Dependence on U does not license dropping the derivatives in P2.

## 3. Complete original wall and exact K_j

On an entire original wall, U=0 gives J=H=0; kappa=1 there. Hence

                  X_j|Gamma_j=eta V_loc.                (P4)

The exact local multiplier has V_loc.nu_1=0 on both branches of the first sheet. On both branches of the second sheet, the physical normal computation of 8648267 gives
V_loc.nu_2=-tau rho beta_rho/N_tau>0 for sufficiently small rho. Indeed tau beta_rho=3D_geo rho^2+O(rho^3)<0 for BOTH tau signs, with the actual fixed material side sigma. At the crossing circle the weight is zero by continuity. Thus P4 has nonnegative normal component on every own-wall point in supp eta, and is zero elsewhere. Consequently

           integral_Gamma_j (-X_j.nu_j)_+ |q_j|^2=0.      (P5)

All complete walls have been evaluated, not discarded. Let Z_j=G_j minus closure(Omega_s) and define

    N_j(epsilon,s)=integral_Zj
                [grad conjugate(U_j) M_j,- grad U_j+W_j,- S_j],
    A_d,j=integral_Gamma_j |d.nu_j| |q_j|^2,
    W_d,j=integral_Gamma_j (-d.nu_j)_+ |q_j|^2
                                    =(Fwd+A_d,j)/2,
    K_j(epsilon,s)=N_j(epsilon,s)-W_d,j.                 (P6)

The equality for W_d,j uses the accepted force identity integral (d.nu_j)|q_j|^2=-Fwd. This is EXACTLY C1.8 for V=0: the removed-cylinder term vanishes, while the complete wall change is -W_d,j. In particular the original translation contribution has not disappeared.

The actual negative budget of this legal multiplier is precisely N_j in P6. At the full conditional collar scope the independently accepted lower bound remains N_j>=E_s/2+Fwd. This is not used to infer any upper estimate below.

## 4. C2.27 with the actual field-dependent coefficients

This section reconstructs, rather than promotes, the exposed C2.27 expansion. For fixed actual j,epsilon,s put

    Dmat_j(z)=diag(M_j,-(z), W_j,-(z)),
    P(z)=(grad p(z),p(z)),
    T(z,x)=(grad_z Phi_k(z-x),Phi_k(z-x)),
    Phi_k(w)=exp(ik|w|)/(4pi|w|).

Dmat is nonnegative and compactly supported on Z_j. Define, in the weak integral sense,

    c0_j=int_Zj P^* Dmat_j P,
    ell_j(x)=int_Zj T(z,x)^* Dmat_j(z) P(z) dz,
    Kmat_j(x,y)=int_Zj T(z,x)^* Dmat_j(z) T(z,y) dz.      (P7)

The exact accepted source representation U_j=p-S_jq_j gives

    K_j=c0_j-2 Re<q_j,ell_j>+<q_j,Kmat_j q_j>-W_d,j,
    c0_j=int_Zj [k^2 d.M_j,-d+W_j,-].                   (P8)

The original-plane mixed term is retained with its sign. For each fixed epsilon the coefficients are bounded on a fixed compact set. On a smooth sheet the absolute integral of |grad Phi| is bounded by a constant times 1+|log dist(z,Gamma)|, whose square is volume-integrable in a tube. The value kernel is less singular. These bounds justify P7--P8 by cutting off the sheet singularity, expanding the finite integrals and passing to the limit. The complete physical smooth q_j and own-side restrictions are used. No inverse of an interior resonant boundary operator occurs.

Because Dmat itself depends on the ACTUAL q_j through P1--P3, P8 is a frozen-source identity. It is not one fixed quadratic form to minimize over free sources. Differentiating it with respect to a source would require differentiating Dmat as well. The original two sources and their complete physical compatibility remain fixed.

For explicit source derivatives, U=p-S_jq_j, grad U=ik d p-grad S_jq_j and Hess U=-k^2(d tensor d)p-Hess S_jq_j. The last expression is taken in the own fluid and then in its smooth own-side boundary limit; no claim of absolute integrability for a twice differentiated diagonal layer kernel is needed.

## 5. A complete, paid upper bound on K_j for every epsilon>0

The pointwise finite-dimensional identity

    ||R(v,z)||_F^2=2|v|^2|z|^2+(v.z)^2

gives ||R(v,z)||_F<=sqrt(3)|v||z|. Define geometric coefficient functions, with zero extensions where appropriate,

    m0=eta[||L(V_loc)||_F+sqrt(3)a_*]
                         +sqrt(3)[|grad kappa|+|V_loc||grad eta|],
    w0=k^2[|d.grad kappa|+eta|div V_loc-a_*|
                                    +|V_loc.grad eta|]
                                             +(a_*/2)|Delta eta|.

Equations P2--P3 give the FULL estimates

    ||M||_F <= m0+2c|U|||Hess U||_F/(kD)
            +sqrt(3)c|J||grad S|/(kD^2)
            +sqrt(3)|J||grad c|/(kD),
    |W| <= w0+kc|J.grad S|/D^2+k|J.grad c|/D.           (P9)

No favorable scalar sign is required for these valid upper bounds. Using |J|<=|U||grad U|, |grad S|<=2|U||grad U|,
|U|/(S+epsilon^2)<=1/(2epsilon) and S/(S+epsilon^2)^2<=1/(4epsilon^2), define finite ACTUAL-source integrals over Z_j,

    I0_j=int [m0|grad U|^2+w0 S
                           +2kc|grad U|^2+k|grad c||U||grad U|],
    I1_j=(1/k)int c||Hess U||_F |grad U|^2
                           +sqrt(3)/(2k)int |grad c||grad U|^3,
    I2_j=sqrt(3)/(2k)int c|grad U|^4.                    (P10)

All coefficient supports are fixed compact sets. Smooth actual own fields make these quantities finite; hidden fluid remains in each integral. For the potential term one can improve the naive epsilon^-2 estimate: S|J.grad S|/D^2<=2|grad U|^2 because S^2/D^2<=1, and S|J.grad c|/D<=|U||grad U||grad c|. Hence

    0<=N_j(epsilon,s)<=I0_j+I1_j/epsilon+I2_j/epsilon^2,
    -W_d,j<=K_j(epsilon,s)
                    <=I0_j+I1_j/epsilon+I2_j/epsilon^2-W_d,j. (P11)

These are estimates of the ENTIRE K_j, not an unnamed remainder and not a minimizer defined to equal the desired bound. The sharper integral expression P9 can of course be used before P10. They do not compare the stated actual source integrals with E_D/k, and so do not establish the required source upper comparison.

## 6. Exact noncritical-wall layer: the removed wall term becomes mixed strain

Write j_q=Im(conjugate(q)grad_Gamma q). Fix a compact original wall patch where Q=|q|^2>=q0>0 and c0=1-eta|Gamma>0. The patch may be localized with a smooth nonnegative weight. Its own outward-to-fluid normal coordinate is x=y+n nu(y), n>0. The region is chosen away from closure(Omega_s); patches approaching c0=0 are handled below by exhaustion.

The exact smooth boundary PDE, with a real mean-curvature coefficient h_Gamma in these coordinates, gives

    U(y,n)=nq(y)-(h_Gamma(y)/2)n^2q(y)+O(n^3),
    S=n^2Q+O(n^3),
    J_T=n^2 j_q+O(n^3),  J_n=O(n^3).                  (P12)

All required differentiated remainders are uniform on this fixed patch. The O(n^2) normal-current term is zero because the second normal jet is a REAL scalar multiple of q. This cancellation matters.

Let f_Q(n)=n^2/(n^2Q+epsilon^2). P12 and differentiation imply, uniformly for 0<n<n0 and 0<epsilon<=1,

    H_T=(j_q/k) f_Q(n)+E_T,   |E_T|<=Cn,
    |partial_n E_T|+|grad_T E_T|<=C,
    H_n=O(n),  |DH_n|<=C,
    |grad_T[(j_q/k)f_Q(n)]|<=C.                         (P13)

For example the errors are smooth bounded multiples of n^3/(n^2Q+epsilon^2) and n^5/(n^2Q+epsilon^2)^2; their n derivatives are bounded because Q>=q0. Differentiation in y is bounded as well. The same estimates survive the exact metric factors and moving orthonormal frame.

Since c(y,n)=c0(y)+O(n) and n f_Q'(n) is uniformly bounded, P3 becomes

    M=(c0/k) f_Q'(n) [nu tensor j_q+j_q tensor nu]+O(1),
    f_Q'(n)=2n epsilon^2/(n^2Q+epsilon^2)^2,   W=O(1).   (P14)

The trace of the leading mixed matrix is zero. This is why div H, and hence W, has no epsilon^-1 wall spike in this layer. The bounds in P14 are uniform on the fixed noncritical patch.

For any tangent vector v, nu.[nu tensor v+v tensor nu]_-nu=|v|/2. To control the O(1) perturbation, the elementary eigenbasis argument proves

    ||A_--B_-||_F<=||A-B||_F                           (P15)

for any two real symmetric matrices: in orthonormal eigenbases of A,B the squared norm is sum_rs |(lambda_r)_--(mu_s)_-|^2 |<e_r,f_s>|^2, bounded by the same expression with lambda_r-mu_s. Thus no operator convexity is presumed.

Now grad U=q nu+O(n), the volume Jacobian is 1+O(n), and
integral_0^ell n f_Q'(n)dn=O(epsilon) uniformly for small fixed ell. Combining P12--P15 yields the exact layer asymptotic

    int_patch int_0^ell [grad bar U M_-grad U+W_-S] dV
       = (1/(2k)) int_patch c0 |j_q|
                         [Q ell^2/(Q ell^2+epsilon^2)] dS
                                               +O(ell+epsilon). (P16)

A fixed smooth patch weight multiplies both sides. For any ell(epsilon)->0 with epsilon/ell(epsilon)->0, this layer therefore tends to

                     (1/(2k)) int_patch c0 |j_q|.        (P17)

This is a computation on the original field, including its complete matrix negative part, not a plane-only approximation. It is the cost generated by changing H from zero on the wall to its tangential source-phase value.

Exhaust the full wall by smooth weights supported where q!=0 and c0>0, staying away from the removed collar. All other budget terms are nonnegative. Since j_q=0 at q=0 and c0|j_q|=0 at c0=0, monotone convergence yields

    liminf_(epsilon->0) N_j(epsilon,s)
           >= (1/(2k)) int_Gamma_j (1-eta)|j_q|.          (P18)

This is only a LOWER bound. It neither deletes the critical wall set nor assumes interior zeros contribute no cost; both remain in P6, P8 and P11.

## 7. The measured phase identity pays a nonzero part of this cost

The accepted complete-wall phase identity in f8b is

    int_Gamma delta Im(conjugate(q) d_T.grad_Gamma q)
                                                    =-k Fgap,
    delta=d.nu, d_T=d-delta nu.

For P=I-d tensor d and j_q tangent, (Pnu).j_q=-delta d_T.j_q. Consequently

    int_Gamma (Pnu).j_q=k Fgap,
    |(Pnu)_T|=|delta|sqrt(1-delta^2)<=1/2.               (P19)

This reconstructs Main02's B/2 identity with B=2kFgap directly from an accepted source statement. It needs no choice of arg q and no extra observation. A sharper L1 consequence than the coarse |Pnu|<=1 estimate is

    (1/(2k)) int_Gamma (1-eta)|j_q|
       >= Fgap-(1/k)|int_Gamma eta(Pnu).j_q|
       >= Fgap-(1/(2k))int_Gamma eta|j_q|.               (P20)

The exact physical leading order m in 8648267 (m in 3N) gives separately on BOTH own-wall sheets
|q_j|<=B rho^(m-1), |grad_Gamma_j q_j|<=B rho^(m-2).
Here one uses the common actual Taylor polynomial on the open E sector: its lower coefficients vanish there, hence the same own-side polynomials vanish identically; smooth own-side Taylor remainders give the derivative bounds. There is no equality of hidden fields. The wall area is bounded by a fixed constant d rho d theta. Thus

    int_Gamma_j eta_s |j_qj|<=C_j s^(2m-2),
    liminf_(epsilon->0) N_j(epsilon,s)
                                      >=Fgap-C_j s^(2m-2)/(2k). (P21)

The cutoff error tends to zero as s->0, but is not on the E_s~s^(2m) scale. The more precise integral P20 remains available without this coarse estimate. The same Fgap appears for both original walls; any convex combination of their P21 bounds keeps it. Subtraction supplies no favorable upper sign.

## 8. What has and has not closed

P1 is one explicit actual-field compact connection. P2--P3 compute all derivatives and the scalar source. P5--P8 evaluate its entire original wall and source remainder; P9--P11 give a complete finite upper bound at every regulator, including every own hidden fluid and the original-plane cross term. P16--P21 identify an actual nonvanishing source-phase cost created by the apparent wall saving.

The missing arrow is still an independent bound of the complete expression P8, or the positive volume P6, by E_s/2+E_D/k. P11 is not that estimate: its coefficients are actual local source derivatives with no established comparison to the far-field constant. The lower wall-layer cost explains why setting the displayed wall budget to zero is not itself progress toward paying the upper target. It does not prove that every field-dependent connection fails.

Interior and critical-wall zero sets remain in the finite-epsilon formulas. No uniform epsilon->0 upper bound, no global phase chart and no general N/X/CB/SC conclusion is asserted. The earlier complete axial-connection theorem remains untouched.

## 9. Nonsingular repair: retain the actual amplitude in the phase current

The wall-layer calculation suggests a concrete repair within this same connection architecture. Replace ONLY H in P1 by the explicitly chosen amplitude-retaining current

                 H_j^cur=J_j/k.                         (P22)

There is no regulator and no phase quotient. The full field is still the original U_j. Set X_j^cur=(1-kappa)d+eta V_loc+(kappa-eta)H_j^cur, a=a_*eta, and C_j^cur=X_j^cur-d. The smooth extension and whole-wall argument of Sections 1 and 3 apply without a denominator. This is the final selected connection for the actual upper comparison; Sections 1--7 document why its normalized predecessor paid an unnecessary wall layer.

Let s_j=U_j-p denote the physical scattered field (the collar thickness remains the scalar s), and put Y_j=H_j^cur-d. The exact incident cancellations are

    Y_j=(1/k) Im[bar p(grad s_j+ik d s_j)+bar s_j grad s_j],
    G_j=Im[bar p(Hess s_j+k^2(d tensor d)s_j)
                                             +bar s_j Hess s_j],
    div H_j^cur=div Y_j=0,   L(H_j^cur)=2G_j/k.           (P23)

Thus the pure coefficient-one plane contributes neither Y_j nor G_j. Both plane/source mixed terms and the scattered quadratic remain. This does NOT reintroduce the cancelled linear source of C1.22: P23 is a coefficient identity for the actual nonlinear multiplier, and no new signed-source coercivity is claimed.

Write c=kappa-eta and define the explicit local geometric terms

    M_b=eta L(V_loc)+a_*eta I+R(V_loc-d,grad eta),
    W_b=k^2[eta(div V_loc-a_*)+(V_loc-d).grad eta]
                                             -(a_*/2)Delta eta.

Every coefficient of the repaired connection is

    M_cur=M_b+(2c/k)G_j+R(Y_j,grad c),
    W_cur=W_b+k^2 Y_j.grad c.                            (P24)

This follows either by direct differentiation or from P3 and div H^cur=0. In particular no pure-plane derivative cost is left in the fixed outer cutoff; it is the actual response Y_j there. The full current and both own hidden fluids are unchanged.

Its complete K_j is again exactly P6 and P8, with Dmat_cur=diag((M_cur)_-,(W_cur)_-). No deleted collar or wall term is needed to pass from one formula to the other. Define the finite actual comparison quantity

    Q_j^cur=int_Zj {
       [||M_b||_F+(2c/k)||G_j||_F
                              +sqrt(3)|Y_j||grad c|]|grad U_j|^2
       +[|W_b|+k^2|Y_j.grad c|]|U_j|^2 }.

Then the complete upper estimate is

    0<=N_j^cur(s)<=Q_j^cur,
    -W_d,j<=K_j^cur(s)<=Q_j^cur-W_d,j.                    (P25)

This upper bound has no regulator singularity. The two explicit source controls

    k|Y_j|<=|grad s_j+ik d s_j|+|s_j||grad s_j|,
    ||G_j||_F<=||Hess s_j+k^2(d tensor d)s_j||_F
                                         +|s_j|||Hess s_j||_F

turn Q_j^cur into a stated finite expression in the original response and its first two derivatives if desired. It is not a far-field-only bound. The coefficient kernels in the frozen-source version of P8 remain source dependent.

On a noncritical wall patch outside supp eta, with kappa=1, the mixed strain is now (2n/k)(nu tensor j_q+j_q tensor nu)+O(n^2), rather than the concentrating P14. Its budget in 0<n<ell is |q|^2|j_q|ell^2/(2k)+O(ell^3), integrated over the patch. This follows from P12 and P15, since G_(n,T)=n j_q+O(n^2), all other G entries are O(n^2), and W=0. Hence this repair has no nonzero collapsing wall-layer fee. P18 is deliberately NOT asserted for P22. Main02's measured phase lower bound by itself cannot force the same layer cost on every field-dependent test.

## 10. Paying the local connection at the actual collar-energy scale

This section gives a sharper upper comparison than the old C1.25 implementation. Define the fully explicit background CURRENT multiplier, without a prescribed collar,

    X_j^0=(1-kappa)d+kappa H_j^cur=d+kappa Y_j, a^0=0,
    M_j^0=(2kappa/k)G_j+R(Y_j,grad kappa),
    W_j^0=k^2 Y_j.grad kappa,
    N_j^0=int_Gj [grad bar U_j (M_j^0)_-grad U_j
                                             +(W_j^0)_-|U_j|^2]. (P26)

Its entire wall is zero. All integrals have fixed compact support, and no current is identified on hidden common fluid. The fixed original pair and kappa determine N_j^0 once and for all.

Inside the tube, kappa=1. The exact difference of the repaired coefficients from P26 is

    Delta M=eta[L(V_loc)-L(H_j^cur)+a_*I]
                              +R(V_loc-H_j^cur,grad eta),
    Delta W=k^2[eta(div V_loc-a_*)
                              +(V_loc-H_j^cur).grad eta]
                                             -(a_*/2)Delta eta. (P27)

The potentially order 1/s vector mismatch is now V_loc-H_j^cur. The constant translation has CANCELLED before estimating. This is the essential improvement over C1.24--C1.25's direct local-to-d cutoff.

For the least actual transverse order m from 8648267, own-side smooth Taylor estimates give in the entire small tube, separately in each G_j,

    |U_j|<=B rho^m, |grad U_j|<=B rho^(m-1),
    ||Hess U_j||_F<=B rho^(m-2),
    |H_j^cur|<=B^2 rho^(2m-1)/k,
    ||L(H_j^cur)||_F<=2B^2 rho^(2m-2)/k.                 (P28)

Their justification is the same open-sector polynomial argument used in Section 7, now retaining two derivatives of the own-side remainder. Here m>=3; a fixed smooth extension is only a device for Taylor's theorem. It is not an equality of the fields behind either wall.

There are geometric constants v0,v1,ell0 so that |V_loc|<=v0 rho, |div V_loc-a_*|<=v1 and ||L(V_loc)||_F+a_*sqrt(3)<=ell0. Choose eta with |grad eta|<=e1/s and |Delta eta|<=e2/s^2, in the fixed physical metric. For s<=s0<=1 and rho<=2s, P27--P28 yield

    ||Delta M||_F<=C_M,
    |Delta W|<=C_W(1+s^-2),                             (P29)

where, for example, one can take

    C_M=ell0+(2B^2/k)(2s0)^(2m-2)
                   +2sqrt(3)e1[v0+(B^2/k)(2s0)^(2m-2)],
    C_W=k^2{v1+2e1[v0+(B^2/k)(2s0)^(2m-2)]}
                                                        +a_*e2/2.

These are fixed source/geometry/cutoff constants. They are not defined as a desired budget. A common B and maxima of geometric constants handle both j simultaneously. The entire tube volume is at most J0 rho d rho d phi d theta, with each angle spanning length 2pi.

The negative-part Lipschitz estimate P15, the scalar Lipschitz estimate and P29 give

    |int_(Zj intersect tube) [n_cur-n_0]|
       <=4pi^2 J0 B^2 {
          C_M (2s)^(2m)/(2m)
          +C_W(1+s^-2)(2s)^(2m+2)/(2m+2)},             (P30)

where n denotes the full nonnegative bulk integrand in P6. The only other difference is removing Omega_s from the background integral. In that collar M_j^0=2G_j/k, W_j^0=0, so P28 gives

    int_Omega_s n_0
       <=(8pi^2 J0 B^4/k) s^(4m-2)/(4m-2).             (P31)

Outside the tube the two multipliers agree exactly; their complete negative wall contributions are both zero. Since m>=3 and s<=s0, P30--P31 establish

    |N_j^cur(s)-N_j^0|<=C_* s^(2m),
    |K_j^cur(s)-(N_j^0-W_d,j)|<=C_* s^(2m).             (P32)

For an explicit sufficient C_*, replace (1+s^-2)s^(2m+2) in P30 by 2s^(2m), replace s^(4m-2) in P31 by s0^(2m-2)s^(2m), and take the resulting printed coefficients. No unnamed connection fee remains.

Accepted 8648267 gives E_s=A_E s^(2m)+O(s^(2m+1)) with A_E>0 for the SAME actual nonzero field. Thus, after decreasing s0 if needed,

    |N_j^cur(s)-N_j^0|<=Lambda_* E_s,
    Lambda_*=2C_*/A_E.                                  (P33)

This is a genuine O(E_s) local connection estimate, improving the prior O(s^(2m-1)) result by one transverse power. It does not supply the required numerical coefficient or control N_j^0. The possibly large constant Lambda_* depends on the actual original pair and is not claimed uniform or smaller than 1/2.

## 11. The complete background source cost and the exact remaining comparison

The repaired construction permits a direct exact evaluation of the signed background. At infinity X_j^0=d and a^0=0; on its entire own wall X_j^0=0. The accepted force/outer stress identity therefore gives

    int_Gj [grad bar U_j M_j^0 grad U_j+W_j^0|U_j|^2]
                                                           =-Fwd.

Define the explicitly nonnegative positive part on the SAME actual coefficients

    P_j^0=int_Gj [grad bar U_j (M_j^0)_+grad U_j
                                             +(W_j^0)_+|U_j|^2].

Separating the exact signed identity yields

                N_j^0=Fwd+P_j^0,
    N_j^cur(s)=Fwd+P_j^0+R_j(s), |R_j(s)|<=Lambda_*E_s. (P34)

These formulas include every original source and every hidden fluid. P_j^0 is explicitly given by P23 and P26; it is not a new free variable or a desired infimum.

For any 0<=lambda<=1, the two own constructions consequently obey

    lambda N_1^cur+(1-lambda)N_2^cur
      =Fwd+lambda P_1^0+(1-lambda)P_2^0
                             +lambda R_1+(1-lambda)R_2. (P35)

The sought source upper bound would require the actual signed local change to satisfy

    lambda R_1+(1-lambda)R_2
       <=E_s/2-Fgap-lambda P_1^0-(1-lambda)P_2^0.        (P36)

P33 pays its absolute local scale but not this sign or the fixed strict gap. In particular shrinking s alone cannot deliver P36: P34 gives N_j^cur>=Fwd-Lambda_*E_s, already larger than E_D/k+E_s/2 whenever (Lambda_*+1/2)E_s<Fgap. This is a limitation of this fully specified implementation, derived without freely optimizing sources or moving a remote profile.

The durable improvement is the local O(E_s) connection P32--P33 and the exact full-source formulas P23--P26. The remaining global positive response P_j^0 and the required signed comparison P36 are explicit. No statement that all field-dependent connections fail is made. The original normalized choice is retained as a diagnosed variant; the final selected current P22 removes its artificial thin-layer fee but still leaves the global source comparison open. General N/X/CB/SC remain open.

## 12. Full leading local fee and its sign for an explicit radial cutoff

The O(E_s) result can be evaluated further, using the SAME actual leading jet rather than varying sources. Choose eta_s=chi(rho/s), where chi is smooth, nonincreasing, 0<=chi<=1, equal to one on a neighborhood of [0,1] and zero for t>=2. This cutoff is smooth at the crossing circle because it is constant there. Put a=a_* in the following one-dimensional coefficients, and denote the least actual transverse order by m as above.

Define the completely explicit nonnegative integrals

    I_grad(m,a,chi)=int_0^2 t^(2m-1)(-t chi'(t)-a chi(t))_+ dt,
    I_mass(m,chi)=int_0^2 t^(2m+1)(chi''(t)+chi'(t)/t)_+ dt,
    L(m,a,chi)=m^2 I_grad+(a/2) I_mass.                  (P37)

The expression chi'/t is zero near t=0. Let ell_0 be the accepted common sector's limiting opening and A(theta) its actual leading coefficient. Then, simultaneously for BOTH original own fields,

    R_j(s)=(pi R_c/2)||A||_L2(Theta)^2 L(m,a,chi) s^(2m)
                                                     +O(s^(2m+1)),
    R_j(s)/E_s -> Lambda_chi,
    Lambda_chi=pi L(m,a,chi)/(m ell_0)>0.               (P38)

This exact leading term retains the entire own fluid near the circle, not only the common E sector. It is the SAME for j=1,2 because the actual leading polynomial is fixed by its restriction on the common open sector and each own smooth wall has a full half-plane as its transverse tangent fluid.

Here is the complete calculation. In the leading physical polar meridian frame, V_loc=-sigma rho e_rho, the theta component of the strain is of smaller order, and the repaired H_j^cur terms contribute only O(s^(4m-2)) to the energy by P28. After rho=st, the two leading meridian eigenvalues of M_cur are

    M_r=a chi-sigma t chi',
    M_phi=a chi+sigma t chi'.                            (P39)

The leading angular-axis eigenvalue is (a+2sigma)chi+sigma t chi'. The actual theta derivative of U has order rho^m, so that eigenvalue contributes two powers later; every mixed-frame error contributes at least one power later. For sigma=+1 only M_phi can be negative; for sigma=-1 only M_r can be negative. In both cases the SUM of their negative parts is (-t chi'-a chi)_+.

The full scalar coefficient has the leading term

    W_cur=-(a/(2s^2))(chi''+chi'/t)+O(s^-1),             (P40)

uniformly on the cutoff transition. The O(s^-1) includes the actual circular metric and the entire k^2 term is O(1). Both error estimates are valid after multiplication by the actual field factors. On the inner region chi=1, M_cur has positive meridian eigenvalues a and positive axial eigenvalue a+2sigma (equal to 3 or 2). Its possible negative potential is O(1), contributing only O(s^(2m+2)); removing Omega_s therefore does not alter the leading coefficient.

The actual leading field on each own transverse half-plane is
U_j=rho^m A(theta) sin(m phi)+O(rho^(m+1)), with the same polynomial extended from the open common sector. The two leading meridian squares are
m^2 rho^(2m-2)|A|^2 sin^2(m phi) and
m^2 rho^(2m-2)|A|^2 cos^2(m phi). Their integrals over ANY half-circle are both pi/2, as is the half-circle integral of sin^2(m phi) in the mass term. Each actual own angular domain differs from its tangent half-circle by O(rho) (indeed the stated exact walls give higher order). The full volume factor is R_c rho[1+O(rho)]d rho d phi d theta. P39--P40 now give P37--P38 term by term. The finite-dimensional negative-part estimate P15 and scalar Lipschitz bound control all matrix/metric perturbations, including eigenvalue crossings. Background removal is O(s^(4m-2)) by P31 and its full-tube analogue, smaller than the stated error for m>=3. No angular phase, hidden fluid, or q_j wall term has been omitted.

The strict sign has a useful explicit lower bound. Write I_chi=int_0^2 t^(2m-1)chi(t)dt, so I_chi>=1/(2m). Integration by parts, with the true smooth endpoint conditions, gives

    int t^(2m-1)(-t chi'-a chi)=(2m-a)I_chi,
    int t^(2m+1)(chi''+chi'/t)=4m^2 I_chi.

Since m>=3 and a is 1 or 4, 2m-a>0. Positive parts dominate these signed integrals. Therefore

    L(m,a,chi)>=m^2(2m+a) I_chi>=m(2m+a)/2,
    Lambda_chi>=pi(2m+a)/(2 ell_0)>1/2.                 (P41)

This is an actual cost of the selected cutoff implementation; it is not a universal lower constant for arbitrary field-dependent multipliers. In particular P34 sharpens to the fully evaluated original-source comparison

    N_j^cur(s)=Fwd+P_j^0+Lambda_chi E_s+O(s E_s),
    K_j^cur(s)=(Fwd-A_d,j)/2+P_j^0
                                      +Lambda_chi E_s+O(s E_s). (P42)

Thus the new local O(E_s) connection is paid with an explicit positive leading fee, while its fixed global source cost is retained exactly. The desired upper comparison is not obtained for this implementation at small s. The next genuinely different improvement would have to change the global current/background or the local connection architecture, rather than reuse the already evaluated cutoff or the normalized-phase wall saving. This does not close the route of all source-dependent compact tests.
