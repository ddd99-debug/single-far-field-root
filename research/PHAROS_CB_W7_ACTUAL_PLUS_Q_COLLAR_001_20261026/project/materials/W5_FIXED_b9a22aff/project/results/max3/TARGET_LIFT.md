# The actual quarter target and one ordinary full-wall probe

Author: max3, W5 continuation round, 2026-10-24.

Status: AUTHOR / UNVERIFIED. Outcome (iii) of the current assignment. No target-accurate ordinary control within the current safety allowance has been proved. The construction below gives a concrete safe candidate, its exact target-dependent error, and the precise missing real-range/price comparison. These formulas are diagnostic, not a new paid W5 estimate or an ordinary impossibility theorem. No review or fact submission was requested.

The external accepted input is the scoped W4 result bd62f7fad5a34b2f, bound to the complete statement/proof and actual verdict listed in READING_LEDGER.md. It is not a W5 predecessor. Its original source/six-root scope remains unchanged. The old A/S drafts are author calculations; the safety argument used here is reconstructed at the actual current state below.

## 1. Current state, actual target, and optical payment

Put t0=3/5, E=D_in=D_src(t0), Gamma=partial E, u=U_E[p], q=partial_nu u, R=Obs(U_B-U_E), e=||R||X=e_in>0, v=||V||X, and T=eV/(4v). B=B_a, V=V_a, k,d,p(x)=exp(ik d.x), n,h, the root branch, and the original X,Y,Y2 are fixed. The material normal points into fluid. All wall integrals use physical dS.

X is the original annular H2 norm on 50/k<|x|<52/k plus full FF4 H2(S2); Y uses 46/k<|x|<54/k. Real inner products are the real parts of those same complex inner products. No observation norm is rescaled. Define

    K phi = Obs E_E^+(q phi),       phi real,

using the complete own-exterior outgoing Dirichlet solver. The graph field increment O(rho)=Obs(U_(Id+H_rho)E-U_E) has derivative DO(0)phi=-K phi. Thus the desired linear residual is R+K phi.

Let gamma=k/(16pi^2), W=W_B=Obs E_B^+(i q_B), m_B=integral |q_B|^2 dS_B, and C_W>=||W||Y. W4 supplies gamma e C_W/m_B<=1/512. The complete optical functional ell=ell_E obeys

    ell(R)=gamma ||F_R||L2^2,
    (ell-ell_B)(Z)=2gamma Re integral F_Z conjugate(F_R),
    ell_B(V)=0,  ell_B(W)=m_B,  ell(K phi)=0.

In particular

    ell(W)>=m_B-2gamma e C_W>=(255/256)m_B,
    |ell(R-T)|<=gamma e^2+2gamma(e/4)e=(3/2)gamma e^2.

Set

    lambda=ell(R-T)/ell(W),
    Zc=R-T-lambda W,     g=-Zc=T-R+lambda W,
    delta_opt=|lambda| ||W||Y.

Then ell(g)=0 and

    delta_opt <= e/340.                                      (1)

This uses the actual denominator reserve, rather than only ell(W)>=m_B/2. It is bookkeeping inside the probe, not a separate carrying result. The full target follows whenever

    ||K phi-g||Y <= epsilon,
    epsilon := 3e/128-delta_opt >= 223e/10880 >0.              (2)

Indeed R+K phi-T=K phi-g+lambda W. The simpler allocation ||K phi-g||Y<=e/64 also suffices. Optical completion has paid only this one scalar component.

The exact source/outer identities at this state are

    R=(2/5)Sl-Sb w+epsilon_t0-H_out,
    b=(eta+(epsilon_0,w)_X/S)/4,
    g=-(2/5)Sl+Sb w+(e/(4v))V
                         -epsilon_t0+H_out+lambda W.         (3)

Here S,l,w,eta have their frozen meanings; H_out is the actual already-executed outer remainder. It is distinguished from the tubular extension H_rho. Neither S nor the source error is reset to e.

## 2. A full-wall support and an independent current H4 allowance

This section fixes the admissible class before testing any target control. It does not use the source-path price as a free budget.

Use the actual positive complete reach r_ref, gap g_B to fixed B, radius44 clearance c44, current zero/support chart buffers, and the actual finite fluid corridors supplied at E by the W4 endpoint construction. Take a positive tubular half-width smaller than one eighth of the complete reach and the relevant gap/clearance buffers. Its closed tube K lies strictly inside B and |x|<44/k. It surrounds the entire wall, including channel and cavity walls. A smaller closed tube supports a smooth cutoff beta in the normal variable, equal to one at zero. The full-wall extension is

    H_rho(y+s nu(y))=beta(s)rho(y)nu(y),  y in Gamma,

and is zero outside K. This is a real ambient displacement. It fixes a neighborhood of B and the observers. No retained-source formula will be used on a generally deformed body.

For definiteness the surface H4 norm is

    ||rho||H4(Gamma)^2 = sum_(j=0)^4 integral_Gamma |nabla_Gamma^j rho|^2 dS.

The ambient H4 norm is the sum of the L2 squared Cartesian weak derivatives through order four on R3. Complete physical atlases and chart changes are fixed at E. Differentiating the tubular coordinates through order four, integrating the finite normal interval, and taking the finite chart comparisons gives

    ||H_rho||H4(R3)<=E_H ||rho||H4(Gamma).

E_H includes the actual tube width, beta derivatives, metric/normal derivatives, and Jacobians. Similarly define E_m for the fixed physical Cm norms. These constants need not be small. If a prior table uses a coordinate Sobolev norm, include both fixed equivalence constants in E_H and the bounds below; do not identify the norms without that conversion.

Here is the complete fixed-space safety argument, reinstantiated at E.

For a=45,56 put Omega_a=B_(a/k)\closure E and V_a={z in H1(Omega_a):z|Gamma=0}. Let M45 and M56 be the separate complete outgoing45 and incoming56 inverse norms at E. They are supplied independently by the W4 endpoint result. Both full sphere DtN operators and the original unit-plane load are retained.

For b supported in K set Phi_b=Id+b, F_b=I+Db, j_b=det F_b, C_b=j_b F_b^(-1)F_b^(-T). The pulled weak operators have metric C_b, mass j_b, unchanged sphere operators and unchanged sphere loads. Let c45,c56 be the coefficient-difference constants into V_a^*:

    ||A_a(b)-A_a(0)|| <= c_a ||b||C1.                         (4)

Let T_* be the complete reference solution operator for (Delta+k^2)z=f, zero full wall trace and outgoing45 condition, for H2 volume forces supported in K. A fixed reference wall/interior atlas gives the Dirichlet H4 estimate with H2 forcing and a global H1 term. Across sphere45, extend by the complete outgoing series; the source vanishes near that sphere, so interior regularity supplies the same order there. Consequently a forward constant T4 satisfies

    ||T_* f||H4(Omega45)<=T4 ||f||H2.                          (5)

T4 includes M45, the reference wall/collar constants, and the full sphere extension/trace norm. The same reference estimates applied to the actual unit-plane field give U4>=||u||H4. Fix Q>=||q||C1. These are current reference quantities, independent of a proposed control.

In three dimensions H3 is an algebra: each third-order product term has an L2 factor and an Linfinity factor; the split second/first derivative terms use H3 into W1,infinity. A fixed extension/atlas constant handles the domain. The inverse series for I+Db and the determinant polynomial therefore give, on a reference radius r_alg>0,

    ||C_b-I||H3+||j_b-1||H3<=C_coef ||b||H4.

Writing L_b=div(C_b grad .)+k^2 j_b and Delta L_b=L_b-L_0 gives

    ||Delta L_b z||H2<=L4 ||b||H4 ||z||H4.                    (6)

All coefficient products are formed before this bound. In particular no H4-to-C6 embedding is used.

On the fixed H4 space with zero inner trace and homogeneous outgoing45 condition, set N_b=T_* Delta L_b and D_b=||T_* Delta L_b u||H4. If theta_b=||N_b||<1, the pulled physical increment is

    u_b-u=-(I+N_b)^(-1)T_* Delta L_b u,
    ||u_b-u||H4<=D_b/(1-theta_b),
    theta_b<=T4 L4 ||b||H4,
    D_b<=T4 L4 U4 ||b||H4.                                  (7)

Equation (7) follows by multiplying the reference equation; uniqueness from (4) identifies this with the actual pulled total field. It retains the entire load, complement, resonances and fluid domain.

Let S2 bound ambient H4 into C2, and S1 its C1 bound. Choose d_*>0, d_*<=1/32, before testing a control. Physical/reference H1 conversions are bounded by

    N(d)=max{(1+d)/(1-d)^(3/2),(1+d)^(3/2)/(1-d)}.

If a particular later consumer requires a physical inverse cap J_a,phys>M_a, choose d_* so N(d_*)^2 M_a<J_a,phys, set

    J_a=(M_a+J_a,phys/N(d_*)^2)/2,
    kappa_a=min{1/4,(1-M_a/J_a)/2}.

Otherwise use J_a=2M_a and the same kappa_a, recording the finite physical bound N(d_*)^2 M_a/(1-kappa_a). This includes the physical-inverse margin reduction of the old addendum. Both radii are treated separately.

The scalar and area transformations are

    a_b=|F_b^(-T)nu|,
    q_b composed Phi_b=a_b partial_nu u_b,
    Phi_b^*dS_b=(j_b a_b)dS.                                 (8)

The fixed trace and surface embedding H4(Omega45)->H5/2(Gamma)->C1 give a constant C_tr. Matrix differentiation on the preliminary radius gives ||a_b-1||C1<=L_a S2||b||H4 and ||a_b||C1<=A_a. Thus

    ||q_b composed Phi_b-q||C1
    <= C_mul[||a_b-1||C1 Q
                    +||a_b||C1 C_tr D_b/(1-theta_b)]
    <= Q_H ||b||H4,                                        (9)
    Q_H=C_mul[L_a S2 Q+(4/3)A_a C_tr T4 L4 U4],

when T4 L4||b||H4<=1/4. The surface Jacobian in (8) is not substituted for a_b.

Define epsilon_q>0 from the REMAINING current conormal margins: smaller transverse-zero disks, minimum singular values of their real q derivatives, common q-image buffers, and q_min/4 on the expanded nonzero support annuli. Also choose the current cap movement constant C_cap from the inverse-chart contraction and the minimum cap clearance c_cap. Reduce epsilon_q by c_cap/[4max(1,C_cap)].

Let z_geom>0 be smaller than one quarter of the actual gap, radius44, downstream corridor, cap and required protected-set clearances, the C2 regraph threshold, and any next-use gap slack that is consumed. Include thresholds on d1=||Db||infinity and r_ref d2=r_ref||D2b||infinity. These choices are made on the current reference material, independently of g.

Choose r_pre<=min{r_alg,1,d_*/S2}, and

    r_H=(1/2) min{
       r_pre, kappa45/(M45 c45 S1), kappa56/(M56 c56 S1),
       1/(4T4 L4), z_geom/S2, epsilon_q/Q_H}.                 (10)

A zero harmless denominator contributes no restriction. All constants in (10) are fixed before the target probe. Equations (4)--(9) prove the complete inverse and q conclusions on ||b||H4<=r_H. Global injectivity follows from ||Db||infinity<1. The normal-chord estimate gives the complete, including nonlocal sheet pairs, reach bound

    reach(Phi_b Gamma)
       >=r_ref(1-d1)^2/(1+d1+r_ref d2)>0.

The lower Lipschitz bound preserves the channel cores and topology; the displacement bound preserves the gap and protected clearances. The inverse-function contraction on each marked q disk keeps its zero and positive derivative singular value. The expanded annulus stays nonzero. The cap centers move by at most ||b||C0+C_cap||q_b composed Phi_b-q||C1<c_cap/2. Hence the prescribed downstream corridors and finite cap cover remain valid. Positive j_b a_b and inverse-chart differentiation give the current physical density and its reciprocal.

Let r_A>0 be the current complete C1 analytic graph radius, obtained from the same reference weak coefficients/inverses, and let S_Gamma,1 be the physical surface H4-to-C1 constant. Finally fix

    eta_H=(1/2)min{r_H/E_H,r_A/S_Gamma,1}.                    (11)

For any smooth real full-wall phi with ||phi||H4<=eta_H the entire ordinary graph rho(u)=u phi, 0<=u<=1, has the safety just proved and is eligible for the complete response calculus. Equation (11) is not fitted to a successful control. High orders are separately charged in PRICE_TABLE.md.

## 3. A concrete target-adjoint ordinary candidate

Let P_E(y) be the complete Y-valued physical-area Dirichlet observation kernel at E, so for smooth data z,

    Obs E_E^+(z)=integral_Gamma P_E(y)z(y)dS_y.

The positive separation from Gamma to the observation annulus and full sphere extension makes every fixed source derivative of this kernel finite. The current full inverse, actual wall atlas, full DtN and trace/kernel constants price these derivatives; no angular or resonant modes are deleted.

For a real Y-dual xi define A_xi(y) by

    xi(K phi)=integral_Gamma phi A_xi dS,
    A_xi(y)=xi(q(y)P_E(y)).

Equivalently the complete W3 incoming56 construction, with source sphere45.75 for Y, gives the smooth conormal a_xi with

    A_xi=Re(q conjugate(a_xi)).                              (12)

This also fixes all signs and conjugations through the preceding kernel definition. The whole-wall formula requires no division by q and is valid at its zeros.

Use the actual target dual xi_g(Z)=(g,Z)_(Y,real) and put A=A_xi_g. It is a smooth real function on the complete wall. Define the finite current quantities

    p_A=||A||H4(Gamma),    m_A=integral_Gamma A^2 dS,
    h_A=K A,              G_A=||h_A||Y^2.                    (13)

They are forward evaluations at the single actual body. In particular

    (g,h_A)_(Y,real)=m_A.

If A=0, use phi=0 and retain the failed gain test. If A is not zero, m_A>0, p_A>0 and G_A>0, the last assertion following from the displayed pairing. Set

    alpha=min{m_A/G_A, eta_H/p_A},
    phi_ad=alpha A.                                         (14)

This is an actual smooth real ordinary profile, supported on the complete Gamma with the independently chosen ambient support K. It uses no carrier, density phase, smoothing parameter or integer selector. Its graph has

    ||phi_ad||H4=alpha p_A<=eta_H,                            (15)
    ||K phi_ad-g||Y^2=||g||Y^2-D_A,
    D_A=2alpha m_A-alpha^2 G_A>=alpha m_A>0                   (16)

in the nonzero case. The equality is expansion of the squared norm; the inequality uses alpha<=m_A/G_A. This is the optimal scalar multiple of this particular target-adjoint profile within its symmetric safety interval.

For the actual quarter target this probe succeeds if

    D_A >= ||g||Y^2-(3e/128-delta_opt)^2.                     (17)

When safety does not bind, D_A=m_A^2/G_A. When it does bind,

    D_A=2 eta_H m_A/p_A-eta_H^2 G_A/p_A^2.

Neither case of (17) is proved for the frozen actual instance. The construction pays safety by scaling down; that scaling can remove the useful amplitude. It is not a solution to the simultaneous target/safety problem.

The source correlation has not been replaced by independent worst-case fields. Let A_Z denote (12) for xi_Z=(Z,.)_Y. By (3),

    A=-(2/5)S A_l+Sb A_w+(e/(4v))A_V
                           -A_epsilon_t0+A_H_out+lambda A_W. (18)

All cross terms of (18) remain in m_A, p_A and G_A. More basically, the exact input is

    g=T+lambda W+Obs(U_E-U_B),
    U_E=w_h^phys Z_h^(-1)b_h+v_h^phys,
    Z_h=t_h^2 A_t0-ik F_h^*F_h,  b_h=4pi F_h(-d),            (19)

at the same frozen (h,beta(t0),u_h(t0)). In (19), F_h is AFFC's ordinary far-field lift matrix, with its original normalization; the observations still use FF4. The actual third coefficient and complete complementary field v_h^phys remain. q is the conormal of this same U_E. Equation (19) is the correlation available to the target-adjoint test.

The read source estimates bound ||epsilon_t||Y and give finite fixed-h derivative/trace constants. The incoming construction bounds p_A and G_A from above. These facts do not furnish the needed lower bound for the signed product gain m_A, or its useful ratio to p_A and G_A. Expanding (18) and bounding its summands separately loses precisely those products. No cancellation giving (17) was established.

## 4. The physical source tangent was tested separately

Let v_src(t0) be the actual full Eulerian source velocity, including radius, rounded-mouth and six-root motion, and let psi=nu.v_src(t0)|Gamma. Differentiating the exact zero-wall equation gives U'_src=-E_E^+(q psi): its boundary value is -q psi, its incident derivative is zero, and full outgoing uniqueness identifies the derivative. Therefore

    K psi=R'_src(t0)=-Sl+epsilon'_t0.                        (20)

The first equality is an actual full-operator identity. The last expression defines epsilon'_t0 using fixed-h differentiability; no derivative bound is inferred from the C0 estimate.

Writing k_s=K psi, p_s=||psi||H4, the exact best safe scalar on this ray is

    c_s=clip((g,k_s)_Y/||k_s||Y^2, -eta_H/p_s, eta_H/p_s),
    ||c_s k_s-g||Y^2
       =||g||Y^2-2c_s(g,k_s)_Y+c_s^2||k_s||Y^2.             (21)

Use zero for a zero response; a zero psi is harmless. No useful bound on (21) follows from the read sources. In particular -Sl cannot replace k_s in (21). Even the model target (3) contains a fixed w/V component; selecting the source scalar alone does not eliminate it. The independently safe curved source path also does not certify its tangent graph c_s psi at unit useful amplitude. Only (11), or a separately proved directional safety test, can certify that graph. Deriving a new normalized source derivative is the other worker's task; it was not attempted here.

## 5. The exact missing ordinary component

Two precise distinctions prevent the W3 paired construction from closing (17) or replacing it automatically.

First, for the actual nonzero-q patch the W3 real pair satisfies

    xi K_pair(phi,r)
      = integral phi Re(q conjugate(a_xi)) dS
                       +(1/4)integral r Im(a_xi/q)dS,
    integral r dS=0.                                       (22)

The phase tests control Im(a_xi/q) modulo its physical-area constant. Together with the ordinary tests they estimate a_xi-i c q, which is the Cauchy datum used for propagation. With r=0 only A_xi is tested. On the nonzero wall,

    A_xi=0  implies  a_xi=i b(y)q with b real,

and (22) contains no ordinary estimate making b constant. The optical condition ell(g)=0 only removes the constant optical direction. A PDE theorem or an actual target pairing estimate controlling the remaining b(y) component has not been supplied. No claim is made that a nonconstant such adjoint actually exists for this E, or that it detects this g.

Second, deleting the phase from a particular paired response cannot be exact. Suppose a real smooth pair (phi0,r0), supported where q is nonzero, has the same observation as a real full-wall ordinary control phi:

    K phi=K phi0+(i/4)Obs E_E^+(r0/conjugate q).

The outgoing difference vanishes on the open observation annulus. Unique continuation on the complete connected own exterior, then the boundary trace, gives

    |q|^2(phi-phi0)=i r0/4

on that patch. The left side is real, so r0=0. This rules out exact absorption of a known nonzero phase response into an ordinary control at the same body. It does not rule out approximation, does not prove that the current target needs phase, and supplies no lower bound exceeding the target tolerance.

For a precise budget diagnostic, view K:H4(Gamma;R)->Y_R and set

    N_ord={xi in Y_R^*: A_xi=0 on the complete Gamma}.

Any ordinary candidate satisfying (2) and ||phi||H4<=eta_H necessarily has

    |xi(g)| <= epsilon ||xi||Y*
                     +eta_H ||A_xi||_(H4(Gamma))*
          for every real xi.                               (23)

For unrestricted H4 controls this is also the separation criterion for membership of g in K(ball_eta_H)+ball_epsilon. Indeed K is compact by the separated smooth kernel; its H4 ball image is compact and convex. If g lies outside its sum with the closed error ball, separating from that closed convex set gives a violated (23). Smooth controls follow from this criterion with strict room in both radii by density; no exact-boundary smoothness is inferred without that room.

Equation (23) is an equivalent diagnostic, not a newly paid inequality. Its numerator for this assignment is exactly

    xi(g)=-(2/5)S xi(l)+Sb xi(w)+(e/(4v))xi(V)
                  -xi(epsilon_t0)+xi(H_out)+lambda xi(W).   (24)

The allocation (2) is sufficient for the full target, not necessary. For the exact unsplit target/safety feasibility test, replace g by T-R and epsilon by 3e/128 in (23). This avoids interpreting failure of the optical error allocation as failure of all ordinary controls.

If the actual target has a component in N_ord beyond the already removed optical direction, (24) is the component to estimate. If that component vanishes, the small ordinary adjoint values in (23) can still require excessive H4 norm. No bound of either kind has been proved. The pair price Bhat controls the combined ordinary/mean-zero phase dual norm, not the ordinary term in (23); it cannot be substituted there. Replacing the old base symbol by D_in leaves this missing comparison unchanged.

## 6. Finite nonlinear realization remains independent

The graph u phi_ad has a current safety certificate and explicit finite-order costs, but its full field response is nonlinear. Even if (17) were proved, the old directional mechanism would additionally require, with every quantity rebuilt at E,

    B_dir,*(1,phi_ad)<=e/160,

including the complete predictor-load and recoupling term on the entire segment. The H4 safety proof controls the full loaded field for conormal safety; it does not prove this predictor-subtracted projected observation estimate. No B_dir test is paid here.

Therefore no actual endpoint with e_out<=e_in/2, no new halving debit, and no endpoint restart certificate is claimed. The displayed graph is an admissible candidate only. The recommendation is outcome (iii): retain the exact target-adjoint and ordinary dual diagnostics, and do not rebase the old pair price as though it settled ordinary control. A broader carrier or transport campaign was not started.
