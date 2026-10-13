# G2 — polarized complex tests with the original source retained

AUTHOR CANDIDATE / UNVERIFIED. No fact submission; no descendants. First formula saved during the bounded reinforcement window. Fixed k>0, d in S^2, p(x)=exp(ik d.x) with coefficient exactly one. D_j have the full original CB hypotheses. Write W_j=1_{G_j}U_j, q_j=partial_{nu_j}U_j, mu_j=q_j delta_{Gamma_j}, with nu_j material outward. In distributions,

    (Delta+k^2) W_j = mu_j.                                      (1)

For an equal-far-field pair h=W_1-W_2 is compactly supported and

    (Delta+k^2)h=mu_1-mu_2=:mu.                                  (2)

Let zeta.zeta=eta.eta=k^2 and a_{zeta,eta}(x)=exp(i(zeta-conj(eta)).x). Direct product differentiation gives the first exact polarized identity

    <mu,a_{zeta,eta}>
       =(2 zeta.conj(eta)-k^2) integral h a_{zeta,eta}.             (3)

No boundary at infinity is suppressed: h is compactly supported and the test is cut off outside a neighborhood of its support. In particular eta=zeta produces a real positive exponential weight exp(-2 Im(zeta).x), but BOTH h and mu remain complex signed, so (3) is not a positive identity. Source-free characteristic moments are only the special case where 2 zeta.conj(eta)=k^2.

The original incident field survives in each completed scattered field t_j=W_j-p: t_j=s_j on G_j and t_j=-p in D_j; (Delta+k^2)t_j=mu_j. It cancels identically in h. Sections1–5 derive the full polarized Green relation with its nonhomogeneous source and outer boundary terms. No uniqueness conclusion is claimed.

## 1. Complete finite-domain source identity for the polarized test

Choose a ball B_R containing both closed obstacles and the support of h strictly in its interior. For any xi in C^3 put psi_xi=exp(i xi.x), lambda_xi=k^2-xi.xi, and

    B_R(t,psi)=integral_{S_R}(psi partial_r t-t partial_r psi).

Distributional Green, or Green on the material and fluid separately, gives

    integral_Gamma_j q_j psi_xi
      =lambda_xi [integral_{G_j cap B_R} s_j psi_xi
                         -integral_{D_j} p psi_xi]
         +B_R(s_j,psi_xi).                                    (4)

Proof: integrate L t_j=mu_j against psi_xi on B_R and transfer L to psi_xi. The complete t_j equals s_j in fluid and -p in material. Its continuous wall trace has no derivative-of-delta source. This proves every sign in (4), including the material term. For the original two characteristic tests take xi=zeta-conj(eta), recovering lambda_xi=2 zeta.conj(eta)-k^2. No limiting R->infinity has been made; complex exponentials may grow there, so that limit cannot simply be set to zero.

For the equal-data pair s_1=s_2 near S_R, both outer Cauchy traces agree and the difference of the B_R terms is exactly zero. The resulting formula is (3). It still retains h on every hidden common-fluid component. It does not set h to zero in such components.

## 2. Original-plane matched diagonal and its definite material term

A useful actual-source polarization retains the unit plane explicitly. Let b be any nonzero real vector perpendicular to d, let a=sqrt(k^2+|b|^2)d, and set zeta=eta=a+i b. Then zeta.zeta=eta.eta=k^2 and

    rho_b=e_zeta conjugate(e_eta)=exp(-2b.x)>0.

Use the source-matched test psi_b=conjugate(p)rho_b. This is an auxiliary mathematical test, not new incidence. Although its factors are characteristic, their product with conjugate(p) is NOT a homogeneous Helmholtz solution:

    L psi_b=4|b|^2 psi_b.                                    (5)

For general real b the coefficient is 4|b|^2+4ik d.b; the perpendicular choice makes it positive and real. Put

    P_j(b)=integral_Gamma_j rho_b conjugate(p)q_j,
    M_j(b)=integral_Dj rho_b,
    I_j(b;R)=integral_{G_j cap B_R}rho_b conjugate(p)s_j,
    B_j(b;R)=B_R(s_j,conjugate(p)rho_b).

The full nonhomogeneous source identity is

    P_j(b)=4|b|^2[I_j(b;R)-M_j(b)]+B_j(b;R).                 (6)

The coefficient-one plane is visible in the strictly positive M_j(b), since p conjugate(p)=1. For the actual pair the COMPLETE subtraction is

    P_1-P_2=4|b|^2[I_1-I_2-M_1+M_2].                        (7)

There is no sign for I_j, for P_j, or for their correlated difference from the present hypotheses. The new-looking positive material term is not a contradiction until those full source terms are controlled. At b=0 equation (6) is the old forward source identity, so the perturbation has not manufactured an independent illumination.

## 3. What the positive exponential energy actually says

For rho=rho_b define the finite weighted completed-scattered energy

    E_rho(t;R)=integral_B_R rho[|grad t|^2-(k^2+2|b|^2)|t|^2],
    C_rho(t;R)=Re integral_S_R rho conjugate(t)partial_r t
                              -(1/2) integral_S_R partial_r(rho)|t|^2.

Multiplying L t_j=mu_j by rho conjugate(t_j), using the actual trace t_j=-p on its own wall, and taking real parts gives

    E_rho(t_j;R)=C_rho(s_j;R)+Re P_j(b).                       (8)

This integration is valid for the continuous piecewise smooth H1 field; the only distributional source is mu_j. The cross term is integrated as
-Re integral conjugate(t)grad(rho).grad(t)
=-(1/2)integral_S partial_r(rho)|t|^2
 +(1/2)integral_B Delta(rho)|t|^2,
and Delta(rho)=4|b|^2rho. No source sign is guessed.

For the equal-data pair the C_rho terms cancel exactly. Let

    K_rho(h)=integral_R3 rho[|grad h|^2-(k^2+2|b|^2)|h|^2],
    X_rho=integral_Gamma1 rho q_1 conjugate(W_2)
                         +integral_Gamma2 rho q_2 conjugate(W_1).

Then the compact relative-field test gives

    K_rho(h)=Re X_rho.                                      (9)

Every opposite-wall trace is retained. They can be supported by hidden common-fluid components and may not be replaced by zero in general. With v=exp(-b.x)h the left side is exactly

    K_rho(h)=||grad v||_2^2-(k^2+|b|^2)||v||_2^2.             (10)

Thus conjugation yields a real quadratic form but increases its negative mass threshold. It does not supply coercivity on the full original class. Formula (9) recovers an automatic zero energy for a nested Dirichlet shell, not vanishing of its field. No shell resonance or hidden-fluid component is removed.

## 4. A positive pairing available from the original measured field

There IS a fully controlled positive complex polarization, provided one uses source-matched derivatives of the actual original U instead of treating an exponential product as homogeneous. It is a consequence/extension of the accepted complete Green identities, not asserted to be a new accepted theorem.

For any constant z in C^3 (in particular a characteristic z), put

    v_z=ik(d.z)U-z.grad U.

Its incident part cancels because z.grad p=ik(d.z)p; hence v_z is an actual outgoing mathematical derivative and requires no additional physical incidence. Let H=div_Gamma nu, z_n=z.nu, z_T=z-z_n nu, and j=Im(conjugate(q)grad_Gamma q). The COMPLETE traces and FF4 field are

    f_z=-z_n q,
    g_z=ik(d.z)q-z_T.grad_Gamma q+H z_n q,
    A_z(omega)=ik[z.(d-omega)]F(omega).                       (11)

Set beta=k/(8pi^2), gamma=beta/2. The full Green polarization for z,w is

    integral_Gamma[conjugate(f_z)g_w-f_w conjugate(g_z)]
                   =i beta integral_S2 A_w conjugate(A_z).   (12)

This is the accepted edce item1 Green convention applied to the explicit actual derivatives (11). The source-sensitive pairing with the ORIGINAL U is also retained:

    integral_Gamma f_z conjugate(q)
              =A_z(d)-i beta integral_S2 A_z conjugate(F),    (13)

where A_z(d)=0 for the explicit reason z.grad p=ik(d.z)p. It is not a deleted forward term. Thus

    integral_Gamma nu |q|^2
              =-beta k integral_S2(d-omega)|F|^2.            (14)

Expand (12). Curvature terms cancel. If S is the symmetric shape operator, then

    div_Gamma[conjugate(z_n)w_T-w_n conjugate(z_T)]=0,

because the two S contractions and the two H terms cancel. Its pairing with grad_Gamma(|q|^2) therefore integrates to zero on the COMPLETE smooth closed wall. The remaining exact relation is

    conjugate(z).M_j w
        =beta k^2 integral_S2 [w.(d-omega)]
                               conjugate[z.(d-omega)] |F|^2, (15)

where the REAL SYMMETRIC matrix is

    (M_j)_{ab}=integral_Gamma_j [nu_a j_b+nu_b j_a
                                  -k(nu_a d_b+nu_b d_a)|q|^2]. (16)

Here j is a tangent vector in ambient coordinates. For z=w,

    (1/2) conjugate(z).M_j z
        =gamma k^2 integral_S2 |z.(d-omega)|^2 |F|^2>0
                            whenever z is nonzero.          (17)

Strictness follows without a free-density assumption. The actual F is not identically zero: otherwise s=0 by the accepted zero-far-field argument, contradicting U=p=0 on the nonempty wall. A continuous nonzero F is nonzero on an open angular patch. A nonzero complex linear form z.(d-omega) cannot vanish on an open sphere patch: its real and imaginary parts would force that open patch into affine planes, hence each nonzero real part vector is impossible. Therefore z=0 is the only zero direction. Equation (17) is a positive, finite quantity computed from the ORIGINAL F, with the full source phase j and coefficient-one incident contribution in (16).

Crucial exact consumer limitation: for an equal-data pair,

    M_1=M_2=beta k^2 integral_S2(d-omega)(d-omega)^T |F|^2>0.  (18)

Both walls carry the SAME positive matrix. A complex z adds no independent Hermitian antisymmetric part: for z=x+iy, conjugate(z).M z=x.Mx+y.My. Thus complex conjugation produces genuine positivity already controlled by the given data, but the positivity does not distinguish the obstacles. Obtaining a contradictory sign or a strict ordering of one complete actual-wall matrix entry is the unpaid physical arrow. No such ordering follows merely from their full boundaries being connected.

## 5. Direct polarization of TWO complex characteristic tests on the actual source

The following is the full forced Green relation, rather than only a test moment. For zeta.zeta=eta.eta=k^2 use the SAME original completed scattered field t_j=W_j-p and set

    T_{zeta,j}=e_zeta t_j,  T_{eta,j}=e_eta t_j,
    a=e_zeta conjugate(e_eta).

The exact distributional equation is

    L T_{zeta,j}=e_zeta mu_j
                    +e_zeta[2i zeta.grad t_j-k^2 t_j].       (19)

The second bracket is a real forcing defect in the calculation and is not omitted. In the actual material, where t_j=-p, it is

    [2k zeta.d+k^2]p.                                      (20)

Thus these modulated tests retain the unit original p as an explicit material volume source, as well as the actual full wall density mu_j. No second scattering experiment occurs. These fields are generally NOT outgoing, so the outer flux below is kept at finite R.

Sesquilinear Green on B_R, including the surface source and all material/fluid pieces, gives

 integral_S_R a[conjugate(s_j)partial_r s_j
                  -s_j partial_r conjugate(s_j)
                  +i(zeta+conjugate(eta)).n |s_j|^2]
   =integral_Gamma_j a[p conjugate(q_j)-conjugate(p)q_j]
      +2i integral_B_R a[zeta.conjugate(t_j)grad t_j
                       +conjugate(eta).t_j grad conjugate(t_j)]. (21)

Here expressions zeta.conjugate(t)grad t mean the scalar product zeta dot [conjugate(t)grad t]. Proof: subtract T_zeta L(conjugate(T_eta)) from conjugate(T_eta)L T_zeta. The two -k^2|t_j|^2 volume terms cancel. The wall contribution uses the actual common trace t_j=-p, giving exactly the first integral on the right. Expanding the outer derivatives gives the displayed i(zeta+conjugate(eta)).n term. The remaining volume integrand has no omitted commutator. Formula (21) holds first piecewise classically; continuity of t_j and the surface source ensure the same weak identity. Intersections of the two original walls are irrelevant to this one-original-field identity.

The material piece of the volume term in (21) is explicitly

    -2k[(zeta-conjugate(eta)).d] integral_Dj a,               (22)

since conjugate(t_j)grad t_j=ikd there. In the actual fluid the full scattered phase current remains. Equal original data cancel the complete left sides of (21), leaving the DIFFERENCE of the complete right sides, including (22) and all hidden-fluid contributions. This is the desired full original-pair polarized consumer; its source terms do not acquire a sign merely because its outer flux cancels.

On the diagonal zeta=eta=a_0+i b, characteristicity gives a_0.b=0. Put J(t)=Im(conjugate(t)grad t). After dividing (21) by 2i, the a_0.grad|t|^2 volume term integrates exactly to the displayed a_0.n outer term, because div(rho_b a_0)=0. They cancel. The complete diagonal reduction is

    integral_S_R rho_b J(s_j).n
       =-Im P_j(b)-2 integral_B_R rho_b b.J(t_j).            (23)

This is a weighted current balance. It contains a signed current, not a positive |t_j|^2 term. For b perpendicular d, the explicit material-current contribution vanishes, but the full scattered current and Im P_j remain. For general b the material term is -2k(b.d)M_j and is retained. Complex conjugation therefore does not create a hidden positive material source in this skew Green relation. Positivity of the different outgoing pairing in (17) remains valid and has the exact two-wall limitation (18).

## 6. Follow-up: testing this measured matrix against the COMPLETE C2.27 form

At 03:31UTC, after saving Sections1–5 independently, G2 read main's MAIN_02_PHASE_CURRENT_CONSUMER.md in full and C2 PROOF.md Section7, including (C2.26)–(C2.27), plus its immediately preceding paid matrix bound. This is exposed cross-use, not independent verification of C2.

C2's actual-source expression is

    K_j=c_C,j-2 Re<q_j,ell_C,j>+<q_j,H_C,j q_j>,
    H_C,j=K_C,j-K_col,j+M_m.                                (24)

In the specified weak form it is defined on the smooth ACTUAL density. The matrix (15) controls radiation of source-matched derivatives, while the full original-plane term -2Re<q_j,ell_C,j> in (24) survives. It is not a phase-current square. On any function space X where ell_C,j is continuous and H_C,j is a bounded form, the direct paid estimate is only

    K_j <= c_C,j+2 ||ell_C,j||_{X*}||q_j||_X
                            +||H_C,j||_{X->X*}||q_j||_X^2.  (25)

This follows from dual Cauchy--Schwarz and the form norm; it is conditional on those specified norms being finite, not a claim that C2's weak kernels are automatically bounded on L2. Smooth Sobolev spaces at fixed geometry can be used, but (25) still requires an UPPER source norm.

The measured matrix supplies no such upper estimate in the derivation here. For example, the full source formula gives a concrete inequality in the OPPOSITE direction. Since |F(omega)|^2 <= |Gamma_j| ||q_j||_L2^2 and integral_S2|d-omega|^2=8pi,

    tr M_j <= (k^3 |Gamma_j|/pi)||q_j||_L2^2.                (26)

It therefore only bounds ||q_j||_L2 from BELOW. Likewise main's legitimate A_j J_j>=B^2/4 is a lower tangential-phase cost, and contains no upper estimate for either norm in (25). The exact remaining bridge is an upper control of the ACTUAL q_j-dependent complete signed form (24), including its linear p term, by the measured radiation matrix and the allowed geometry. No inference reversing (26) or the main phase-current inequality is valid. This audit does not claim an impossibility theorem for estimates exploiting further original-pair correlations.

G1's exposed frontier was read only after the independent body was saved. Its high-tangential-frequency characteristic-cap cancellation is consistent with (3): removing tangential oscillation by a conjugate diagonal pays lambda=k^2+4|Im zeta|^2, or 4|b|^2 after matching conjugate(p). The corresponding actual h volume is part of the leading equation, not an exponentially negligible remainder. No G1 formula is used as a proved predecessor here.

## 7. Scope and frozen handoff

The principal body is (1)–(26). It contains an explicit full two-test forced Green relation, an original-unit-plane material term, and the precise positive outgoing derivative matrix that is computable from the given data. It does NOT close general N, X, CB, or SC. All new statements are author candidates; edce's accepted source/Green identities are used only at their actual general own-exterior scope. No descendant, native submission, mathematical computation, physical counterpair/root/radius/donor search, or external publication was performed by G2.
