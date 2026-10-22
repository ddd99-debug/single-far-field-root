# D1 continuation 01 — source-matched outgoing resolvent test

AUTHOR CANDIDATE ONLY. No fact submission, descendants, computation, or new physical measurement. This continues the same Stage08 and D1 home. The direct human quota override and LIVE_STAGE.json were actually read; the former absolute stop is superseded. The original D1 body is preserved.

## First actual formulas

Keep both complete original obstacles and own exteriors G_j, with U_j=p-S_jq_j, p=exp(ik d.x) of coefficient one, L=Delta+k^2, and the FF4 convention. Let chi be a nonnegative real smooth compactly supported weight. On EACH own exterior set

    f_j=chi U_j,
    z_j=K_j f_j=R f_j-P_j((R f_j)|Gamma_j),
    R f=Phi_k*(1_Gj f),  L K_j f=-f,
    z_j|Gamma_j=0,  B_j=F_{z_j}.

P_j is the full outgoing exterior Dirichlet solution operator. The construction uses no interior inverse and omits no wall, hidden fluid, or resonant mode. Write gamma=k/(16 pi^2), beta=2gamma. The full mixed volume term has the derived sign

    Im integral_Gj conjugate(f_j) z_j
       = gamma integral_S2 |B_j|^2 >=0.                 (1)

Green with the ORIGINAL U_j, separately on each own exterior, gives

    M_j:=integral_Gj chi |U_j|^2
       =B_j(d)-i beta integral_S2 B_j conjugate(F_j),   (2)
    B_j(-d)=integral_Gj chi U_j^2.                     (3)

In particular the forward plane term in (2) is retained, not discarded. Under equal original data F_1=F_2=F,

    M_1-M_2=(B_1-B_2)(d)
             -i beta integral_S2(B_1-B_2)conjugate(F). (4)

The exact residue is a NEW TEST response B_1-B_2, not the given zero original response F_1-F_2. Equations (1)--(4) alone do not identify these two responses. The complete proof and measured-derivative elimination follow below.

The original plane/source mixed term is visible before any estimate:

    M_j=integral_Gj chi
          -2 Re integral_Gj chi conjugate(p) S_jq_j
          +integral_Gj chi |S_jq_j|^2.                 (5)

This is an evaluated nonnegative square on the actual source, not positivity of an arbitrary free density. It is different from the previous forced test R(conjugate(h)), whose pairing was -||h||^2.

## 1. Domains, construction, and the complete sign calculation

All Hilbert inner products below are conjugate-linear in the first entry. Write (a,b)_G=integral_G conjugate(a)b. No smoothness of the boundary of a filled region is assumed. Initially chi is as above; all conclusions (1)--(5) hold more generally for a nonnegative bounded measurable weight of compact support in the closure of the own exterior. Thus chi=1_O for an actual bounded filled region is allowed.

For compact f in L2(G), extend f by zero into the material. Rf=Phi_k*f is locally H2 and outgoing, and its complete wall trace is H^{3/2}. The full exterior Dirichlet solution P((Rf)|Gamma) exists and is locally H2 up to the original smooth wall. Consequently

    Kf=Rf-P((Rf)|Gamma)

is locally H2, has zero complete Dirichlet trace, is outgoing, and solves LKf=-f. Existence and uniqueness use the own-exterior Dirichlet operator from accepted edce6d1507222d53, statement item 1 and proof Section 0. They do not invert a single-layer trace or any interior spectral block. In particular f can contain every component of an actual resonant eigenfield.

Choose R large enough that supp(f) and the complete original obstacle lie strictly inside B_R. Put z=Kf, B=F_z, and r=partial_nu z. Green's first identity gives

    -integral_G conjugate(z)f
      =integral_SR conjugate(z)partial_R z
         -integral_(G cap B_R)(|grad z|^2-k^2|z|^2).

The own-wall term is zero because z=0 on ALL Gamma. The imaginary part of the outer flux tends to gamma||B||^2. Since
Im[-(z,f)]=Im(f,z), this proves (1) with its stated sign. The form whose imaginary part is taken contains the entire compact source and the entire own-exterior response, not a reduced spectral inverse.

For f=chi U, Green's second identity with the ACTUAL U has zero inner-wall flux and gives

    -integral_G conjugate(U)f
      =lim_R integral_SR [conjugate(U)partial_R z
                              -z partial_R conjugate(U)].

The unit-plane part is -B(d); the conjugate-scattered/outgoing part is i beta integral B conjugate(F). These are exactly the FF4 signs proved in edce Section 2. Moving signs gives (2). With U rather than conjugate(U), the outgoing/outgoing part tends to zero and the plane contribution is -B(-d), proving (3). Neither forward plane term is inferred to vanish.

If chi is nonzero on an open fluid set, then M=integral chi|U|^2>0 by own-exterior unique continuation and U=p+s with coefficient one. More generally the conclusion needs only M>0. Equation (2) then implies B is not identically zero. Thus (1) is STRICTLY positive on this actual source-matched class:

    E_f:=Im(f,Kf)=gamma||B||^2>0 whenever M>0.          (6)

For comparison, the imaginary part can vanish for other compact forcing. Strictness here is proved using the original U and its plane term, not asserted for arbitrary volume densities.

## 2. The source-sensitive derivative matrix, reconstructed at this scope

For a constant complex vector a define on each own exterior

    v_{j,a}=ik(d.a)U_j-a.grad U_j.

Its incident term cancels exactly. It is an outgoing homogeneous mathematical derivative of the given field, not a response to an extra illumination. Under matching its far field is the common function

    A_a(omega)=ik[a.(d-omega)]F(omega).                 (7)

On the complete original wall, with H=div_Gamma nu and a_T=a-(a.nu)nu,

    f_a=v_a|Gamma=-(a.nu)q,
    g_a=partial_nu v_a=ik(d.a)q-a_T.grad_Gamma q
                                      +H(a.nu)q.       (8)

Use the standard real coordinate vectors to define A_i and the real symmetric matrix

    Rmat_ab=gamma integral_S2 conjugate(A_a)A_b
        =gamma k^2 integral_S2(d_a-omega_a)(d_b-omega_b)|F|^2.
                                                               (9)

Here A_a in the first expression means A_{e_a}, not an arbitrary vector parameter. For any nonzero complex coefficient vector c, c^*Rmat c=gamma||A_c||^2>0: F is nonzero on an open sphere patch, while c.(d-omega) cannot vanish on such a patch unless c=0. The nonvanishing of F follows from zero-far-field uniqueness and the impossibility p=0 on a nonempty sound-soft wall. Thus Rmat is positive definite. The symbol R continues to mean convolution with Phi_k; Rmat is the finite matrix.

For clarity, this is half of G2's measured matrix. With J_Gamma=Im(conjugate(q)grad_Gamma q), its complete wall form is

    2Rmat_ab=integral_Gamma [nu_a(J_Gamma)_b+nu_b(J_Gamma)_a
                         -k(nu_a d_b+nu_b d_a)|q|^2].   (10)

Indeed substitute (8) in the complete outgoing Green polarization. Curvature contributions cancel, and the tangential divergence of nu_a(e_b)_T-nu_b(e_a)_T is zero because the shape operator is symmetric. Integration over the full closed wall removes the real antisymmetric derivative part; the displayed symmetric phase-current term remains. The same derivation applies independently on BOTH original walls.

Retain also the measured real force vector

    Q=integral_Gamma_j nu_j |q_j|^2
      =-beta k integral_S2(d-omega)|F|^2.              (11)

It is the SAME on both walls. This follows by applying the full source formula to v_{j,a}: its source pairing is -a.Q, its forward value A_a(d) is zero for the explicit reason (7), and the remaining term is beta k integral [a.(d-omega)]|F|^2. In particular d.Q=-Fwd<0; hence Q is nonzero. Formula (11) retains the incident contribution that generated v_a and is not a source-free stress assumption.

## 3. Exact removal of the measured derivative channels

Fix one of the source-matched tests z_j=K_j f_j and its far field B_j. The following formulas first use all three derivative directions. Define

    b_(j,a)=gamma integral_S2 conjugate(A_a)B_j,
    alpha_j=Rmat^{-1}b_j,
    H_j=b_j^*Rmat^{-1}b_j,
    B_j^perp=B_j-A_{alpha_j},
    Z_j=z_j-v_{j,alpha_j}.                              (12)

Then gamma||B_j^perp||^2=E_j-H_j>=0, where E_j=gamma||B_j||^2. This is the actual orthogonal projection in radiation space; Rmat is the measured matrix (9), and its inverse is an ordinary positive 3-by-3 inverse. It is not a hidden inverse on a filled eigenspace.

Let

    c_(j,a)=(f_j,v_{j,e_a})_Gj,
    C_j=alpha_j^T c_j.

For smooth real chi, direct integration by parts on the entire own exterior gives the explicit full-source vector

    c_(j,a)=(1/2) integral_Gj (partial_a chi)|U_j|^2
             +i[k d_a M_j-integral_Gj chi J_(j,a)],
    J_j=Im(conjugate(U_j)grad U_j).                      (13)

No phase-current term is omitted. The own wall contributes zero because U_j=0 there; the compact weight removes infinity. A nonconstant chi can therefore produce a real part as well as an imaginary current term.

The corrected test has the SAME forcing LZ_j=-f_j, but its complete wall traces are

    Z_j|Gamma_j=(alpha_j.nu_j)q_j,
    partial_nu_j Z_j=r_j-g_{alpha_j},
    r_j=partial_nu_j K_j f_j.                           (14)

The exact volume and wall costs are

    Im(f_j,Z_j)=E_j-Im C_j,
    Im integral_Gamma_j conjugate(Z_j)partial_nu_j Z_j
                                  =Im C_j-H_j.         (15)

Here is the cross-term proof of the second equation. Green with v_{alpha_j} and z_j gives

    integral_Gamma_j conjugate(f_{alpha_j})r_j
       =(v_{alpha_j},f_j)+i beta integral B_j conjugate(A_{alpha_j})
       =conjugate(C_j)+2i H_j.

Also Im integral conjugate(f_{alpha_j})g_{alpha_j}=H_j. Substituting the minus sign between Z_j's wall value and f_{alpha_j} proves (15). Thus the complete Green identity reads

    E_j-Im C_j=(E_j-H_j)-(Im C_j-H_j),                  (16)

with every term actually evaluated. Removing radiative derivative components does not remove their full-wall price.

The ORIGINAL plane coupling of this corrected test is, separately on each own exterior,

    M_j+alpha_j.Q
       =B_j^perp(d)-i beta integral B_j^perp conjugate(F),
    B_j^perp(d)=B_j(d).                                 (17)

To check the additional term, Green with U_j and a forced test of boundary value b gives
(U_j,f_j)+integral b conjugate(q_j)=B(d)-i beta integral B conjugate(F).
Use (14) to obtain alpha_j.Q. The derivative projection cannot change the forward plane value because A_alpha(d)=0. Treating it as a zero-wall correction would lose precisely this alpha_j.Q term.

## 4. A concrete source-neutral choice on ALL actual filled regions

For the original equal-data pair let E be its unbounded common exterior and let

    O_j=G_j minus closure(E),  u_j=U_j|O_j,
    f_j=1_Oj U_j,  M_j=||u_j||^2.

All hidden common-fluid components on that side are included. Accepted fact 4cd51a75ed22d09d, statement item 1 and proof Sections 1--2, supplies u_j in H_0^1(O_j) and Lu_j=0 for every nonempty O_j, without a regularity or finite-component condition on its boundary. At least one O_j is nonempty if the obstacles differ. For an empty O_j every field in this construction on that side is zero.

The complete variational eigenspace is retained. In particular coordinate multiplication is in the Dirichlet operator domain and

    L(x_a u_j)=2 partial_a u_j,
    (u_j,partial_a u_j)=0 for EVERY coordinate a.        (18)

For the second equality, pair the first with u_j and use self-adjointness; this controls the imaginary part as well as the real part. Hence the exact source overlap in (13), now evaluated without differentiating 1_Oj, is

    c_j=ik M_j d.                                      (19)

This is not a simple-spectrum or real-eigenfunction assertion.

Select the common real subspace

    S={a in R3: a.d=0 and a.Q=0}.                       (20)

Its dimension is at least one. If Q is parallel to d it has dimension two; otherwise it is the line spanned by d cross Q. Choose any real orthonormal basis t_1,...,t_m of S, m=1 or 2. Restrict (9) to that basis, obtaining the positive definite measured matrix Rmat_S. Define explicitly

    b_(j,r)^S=gamma integral conjugate(A_{t_r}) B_j,
    lambda_j=(Rmat_S)^(-1)b_j^S,
    a_j=sum_r (lambda_j)_r t_r,
    H_j^S=(b_j^S)^*(Rmat_S)^(-1)b_j^S,
    B_j^0=B_j-A_{a_j},
    Z_j^0=K_j(1_Oj U_j)-v_{j,a_j}.                     (21)

This is the promised full concrete source-matched test on both ORIGINAL walls. It is defined by known mathematical operations on the actual U_j, the full own-wall resolvent, and the measured derivative Gram matrix. No test far field is assumed measured, and no complete Green kernel is recovered from the given one incident column.

Equations (18)--(20) force BOTH C_j=0 and a_j.Q=0. Consequently the full evaluated residue is

    LZ_j^0=-1_Oj U_j,
    Z_j^0|Gamma_j=(a_j.nu_j)q_j,
    integral_Gamma_j Z_j^0 conjugate(q_j)=0,

    Im integral_Oj conjugate(u_j)Z_j^0=E_j,
    Im integral_Gamma_j conjugate(Z_j^0)partial_nu_j Z_j^0=-H_j^S,
    gamma||B_j^0||^2=E_j-H_j^S,

    M_j=B_j^0(d)-i beta integral_S2 B_j^0 conjugate(F).
                                                               (22)

For a nonempty O_j, BOTH E_j>0 and E_j-H_j^S>0. The first follows from Section 1. If B_j^0 were zero, the final equation in (22) would give M_j=0, contradicting the nonzero actual filled field. Thus even after all these source-neutral measured derivative channels are removed, a strict outgoing response survives. The positive mixed volume term is paid by the positive residual radiation PLUS the full negative wall flux:

    E_j=(E_j-H_j^S)+H_j^S.                             (23)

Equation (22) is neither the automatic homogeneous nonradiation identity nor a new scattering experiment. Its forcing is the actual filled source; its complete volume sign and every wall and original-plane fee have been calculated.

There is also a quantitative paid consequence using only the given F on the comparison side. For every a in S, integral A_a conjugate(F)=0 by (11); hence projecting away these channels does not change the radiation pairing with F. Cauchy--Schwarz in (22), with the accepted optical identity Im F(d)=gamma||F||^2, gives

    |B_j(d)-M_j|^2
       <=4 Im F(d) [E_j-H_j^S].                        (24)

This is an actual estimate. It retains the unknown forward TEST amplitude B_j(d); dropping it would be a new unsupported assumption. There is no claimed geometry-uniform lower bound for the right side in terms of M_j alone.

## 5. Exact pair residue, including every hidden-fluid component

The same E,F,Q,S and measured Rmat_S are used for both original walls. The forced fields, normal traces, sources and masses remain separate. Formula (22) gives exactly

    M_1-M_2=(B_1^0-B_2^0)(d)
               -i beta integral(B_1^0-B_2^0)conjugate(F),
    M_1+M_2=(B_1^0+B_2^0)(d)
               -i beta integral(B_1^0+B_2^0)conjugate(F).
                                                               (25)

The sum is strictly positive for distinct original obstacles. It is not identified with the norm of the compact relative field. In particular, if H denotes all bounded common-fluid components, its contribution to M_1+M_2 is integral_H(|U_1|^2+|U_2|^2), whereas the norm of the compact relative field has integral_H|U_1-U_2|^2. None of these actual fields is set equal on H.

In the strictly nested original case D_1=D_- compactly contained in D_2=D_+, O_1=Omega=D_+ minus closure(D_-), O_2 is empty, and

    M=||U_-||_L2(Omega)^2>0,
    Z_-^0=K_-(1_Omega U_-)-v_{-,a_-},  Z_+^0=0,
    M=B_-^0(d)-i beta integral B_-^0 conjugate(F),
    Im integral_Omega conjugate(U_-)Z_-^0=E_->0,
    Im integral_Gamma_- conjugate(Z_-^0)partial_nu_-Z_-^0=-H_-^S,
    gamma||B_-^0||^2=E_--H_-^S>0.                      (26)

The outer obstacle's original plane equation and original density are still present through the same F and Q, which each original wall satisfies independently. Its test is zero because the assigned compact source on its own exterior is zero, not because its original density was removed. No shell eigenvector is selected or omitted: the source is the entire actual u.

The first unpaid arrow is now precise. Original data matching supplies F_1=F_2. It supplies no equality or opposite-sign bound for the NEW source-matched responses B_1^0 and B_2^0. In N, a contradiction would need to force the explicit optical residue in (26) to vanish or have the wrong sign. Instead it currently evaluates to M>0 with all fees retained. In the general pair the strictly positive sum in (25) likewise has a nonzero test response that has not been prohibited. Positivity of the full mixed term is genuine; an independent matching-state annihilation has not been proved.

## 6. Comparison with C2's actual Green source form

The plane/source mixed term can be retained even after the finite measured projection. Let T_j map a compact own-exterior L2 forcing f to the far field of K_j f, and let P_S be the orthogonal projection onto span{A_{t_r}}. These are mathematical test operators at the given geometry, not additional measured data. Define

    B_j^p=(I-P_S)T_j(1_Oj p),
    B_j^q=(I-P_S)T_j(1_Oj S_jq_j).

Then, using the COMPLETE actual original layer,

    B_j^0=B_j^p-B_j^q,
    E_j-H_j^S
      =gamma||B_j^p||^2
          -2gamma Re integral conjugate(B_j^p)B_j^q
          +gamma||B_j^q||^2.                           (27)

Every term is finite at the fixed geometry. The maps from compact L2 forcing to its own-wall trace correction and to its far field are bounded on a fixed enclosing compact set by the construction in Section 1. The actual S_jq_j is smooth up to its own wall from the exterior, so the indicated sources are in L2. Equation (27) avoids assuming a pointwise bounded coincident-sheet Green kernel.

This has the same necessary source accounting as C2.27: a pure plane term, a full linear plane/source term, and a source quadratic. Here the final quadratic is nonnegative because it is an explicitly projected radiation norm. That does NOT make the linear mixed term vanish. By contrast, C2.27 has the signed compact stress kernel K_C-K_col+M_m. No inequality relating that signed kernel to the present radiative form has been proved. The measured positive derivative matrix alone does not create that missing comparison or an upper norm estimate for the actual q_j.

For reference, the all-three-direction projection in Section 3 also has an entirely measured residual comparison. Define

    F_perp=F-A_eta,  eta=(i/2)Rmat^{-1}Q,
    H_F=gamma||F_perp||^2
       =gamma||F||^2-(1/4)Q^T Rmat^{-1}Q>0.

The strict inequality holds because F=A_eta on a nonempty open angular patch would imply 1=ik eta.(d-omega) there, impossible for any constant eta. Orthogonality and (17) give

    |B_j(d)-M_j-alpha_j.Q|^2
                 <=4 H_F(E_j-H_j).                    (28)

Thus even the full measured matrix elimination leaves an explicit forward test amplitude and the original plane/complete-wall pairing. The source-neutral choice (20) was used in (22) precisely to retain a proved sign for the COMPLETE volume term without deleting those fees.

## 7. The test in complete original layer variables

The test need not be treated as an unspecified far-field inverse. All its induced wall sources can be displayed on the ORIGINAL wall. For f_j=1_Oj U_j put a_j^raw=(R f_j)|Gamma_j and let Lambda_j be the full own-exterior outgoing DtN map, with the material normal. Then

    r_j=partial_nu_j R f_j-Lambda_j a_j^raw,
    z_j=R f_j-S_j r_j in G_j,
    S_j r_j=R f_j THROUGHOUT D_j.                       (29)

The last two identities follow either by the full forced Green representation or by extending z_j by zero into D_j: its distributional L-source is -f_j+r_j delta_Gamma_j. Convolution with Phi_k gives exactly Rf_j-S_jr_j. This includes the induced whole-interior Cauchy relation, rather than only a possibly resonant first-kind wall trace equation. The original actual source is still U_j=p-S_jq_j; r_j is the separately constructed test source.

Moreover each coefficient used in the source-neutral projection has an explicit COMPLETE wall expression. For a real t_r in the basis of S, the source overlap (v_{t_r},f_j) is zero by (18)--(20), so the mixed Green identity from Section 3 yields

    b_(j,r)^S=(i/2) integral_Gamma_j
                       (t_r.nu_j)conjugate(q_j)r_j.     (30)

For m=1, lambda_j=b_j^S/Rmat_S and H_j^S=|b_j^S|^2/Rmat_S. For m=2, (21) is the explicit inverse of the positive 2-by-2 matrix with entries (9). There is no infinite-dimensional projection or unnamed optimization. These formulas do not assume that r_1 and r_2 match merely because q_1 and q_2 give the same original F.

For the final corrected test write

    b_j^wall=(a_j.nu_j)q_j,
    r_j^0=r_j-g_{a_j},
    DL_j b(x)=integral_Gamma_j partial_nu_y Phi_k(x-y)b(y)dS_y.

The full volume/single/double-layer representation and its complete interior row are

    Z_j^0=R f_j+DL_j b_j^wall-S_j r_j^0 in G_j,
    S_j r_j^0-DL_j b_j^wall=R f_j THROUGHOUT D_j,

    B_j^0(omega)=integral_Gj exp(-ik omega.y)f_j(y)dy
       +integral_Gamma_j [-ik(omega.nu_j)b_j^wall-r_j^0]
                                      exp(-ik omega.x)dS_x. (31)

Indeed the zero-filled corrected test has distributional source
-f_j+r_j^0 delta_Gamma_j+div(b_j^wall nu_j delta_Gamma_j).
The last term produces +DL_j b_j^wall after convolution with -Phi_k. This checks the double-layer sign. It also shows why a nonzero corrected trace cannot be silently filled by zero without its dipole sheet.

Equations (29)--(31), together with (22), are a full original-layer realization of the test and its exact residue. The forward value B_j^0(d) in (22) is the value of (31), with its explicit volume, double-layer and single-layer contributions. No term is an extra measured illumination, and none is set to zero by original matching.

## 8. Trying to remove the last measured-F cross term

The last scalar cross term in (22) can itself be eliminated as a RADIATION component, because s_j is the actual outgoing field with the given far field F. This is an additional concrete attempt, and its full residue must also be paid. Put

    E_F=gamma||F||^2=Im F(d)>0,
    theta_j=(integral B_j^0 conjugate(F))/||F||^2,
    P_j^vol=integral_Oj conjugate(u_j)p,
    Y_j=Z_j^0-theta_j s_j,
    B_j^sharp=B_j^0-theta_j F.                          (32)

Since F is orthogonal to every A_a with a in S, this removes a separate orthogonal channel. Hence

    integral B_j^sharp conjugate(F)=0,
    gamma||B_j^sharp||^2=E_j-H_j^S-E_F|theta_j|^2>=0.    (33)

Equation (24) is exactly the nonnegativity in (33), since (22) gives
B_j(d)-M_j=2i E_F theta_j. It was not an independent upper bound on the source form.

The actual scattered field has wall trace -p. Therefore the full corrected trace and ORIGINAL-source pairing are

    Y_j|Gamma_j=(a_j.nu_j)q_j+theta_j p,
    integral_Gamma_j Y_j conjugate(q_j)
                              =-theta_j conjugate(F(d)).
                                                               (34)

The sign is checked directly from the complete source formula
F(d)=-integral_Gamma_j exp(-ik d.x)q_j. Taking its conjugate gives
integral p conjugate(q_j)=-conjugate(F(d)). Thus the unit plane has reappeared on the WHOLE original wall; it has not been annihilated by removing the measured F channel.

On the actual filled source,

    (f_j,s_j)=M_j-P_j^vol.

Combining this with the complete cross Green calculation in Section 3, now for the homogeneous outgoing correction v_{a_j}+theta_j s_j, yields

    Im integral_Oj conjugate(u_j)Y_j
                      =E_j-Im[theta_j(M_j-P_j^vol)],

    Im integral_Gamma_j conjugate(Y_j)partial_nu_j Y_j
            =Im[theta_j(M_j-P_j^vol)]-H_j^S-E_F|theta_j|^2,

    M_j-theta_j conjugate(F(d))=B_j^sharp(d).           (35)

The cross radiation term with F is now zero, but its full original-plane wall pairing and the source-specific overlap P_j^vol remain. No sign for the subtracted mixed quantity in (35) has been derived; dropping P_j^vol would be the old source-loss error in a different test. The complete source-selected volume form in (22) has a proved sign; no such sign has been established for this further correction.

For N, P_-^vol is exactly the whole-shell original-plane overlap integral_Omega conjugate(U_-)p; the full u is retained. There is no argument here forcing it to vanish, to have a prescribed phase relative to theta_-, or to satisfy an upper estimate sufficient for a contradiction. If B_-^sharp were zero, (35) would give the explicit condition M=theta_- conjugate(F(d)), rather than M=0. Thus even eliminating every retained measured-F cross term has not supplied a matching-state annihilator; it has moved the still-unpaid original source into (34)--(35).

This is the natural mathematical boundary of this continuation: both the signed test (22) and the attempted last cross-term cancellation (35) have complete, evaluated residues. A new argument must control the actual forward test response or the whole-shell/filled-plane overlap; merely deleting a homogeneous radiation component will not do so.

## 9. Candidate outcome and exact scope

The main new test is (21) and its fully evaluated residue is (22), with the pair and original N specializations (25)--(26). It uses both full own exteriors, the source-matched forcing 1_Oj U_j, and only a finite projection of mathematical outgoing derivatives whose common Gram matrix is computed from the given F. Both M_j and the mixed-volume sign are derived on the actual fields. All full-wall normal costs and the coefficient-one forward plane terms survive.

The construction gives a strict positive outgoing remainder after source-neutral derivative elimination. The additional attempt (32) removes the cross radiation pairing with F but leaves the exact original-plane wall and volume costs (34)--(35). Neither construction gives a universal separator annihilating every matching state. No theorem excluding an original unequal pair follows, and general N/X/CB/SC remain open. This limitation is specific to the exact evaluated constructions, not an impossibility claim about all adjoint tests. All new claims remain AUTHOR/UNVERIFIED pending any later review assigned by main; no native submission is made by D1.
