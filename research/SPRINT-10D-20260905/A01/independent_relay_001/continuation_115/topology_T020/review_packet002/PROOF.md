# Complete mathematical proof of the declared bounded object

All occurrences of Part I section5 estimation width are implemented at H_g=H_infty followed by restriction as its section8 states. Part I-A then proves norm holomorphy for this one actual residual curve at H_g from its uniform endpoint bound. No estimate in H_f alone is fed to an H_g-domain K.

# Part I. Old common-domain predictor and complete transfer

## 2. The exact majorants and the SAME norm

Use T for the original C105 complex t radius and U for its complex lambda neighborhood; tau_old<=T and t0=tau_old/4. Let

    Gnorm(xi-xi_seed)=||Phi-bw||_(12,H_infty)+|Q-qbar|.

This is the actual C105 logarithmic-derivative geometry product norm. Restriction to a fixed smaller permitted H_f only decreases it. Do not replace it by A004's divided-by-bw norm without its conversion constants.

Let B_xi denote the actual nonnegative uniform SUMMED geometry majorant in U18 at the retained norm, bounding sum ||Delta Phi_n||+sum |Delta Q_n|. Let

    B_src = sup_(|t|<T,lambda in U)
        [||t(p^+-q0^+(lambda))||_L
                       +||t(p^--q0^-(lambda))||_L].       (7.1)

All initial sources have c=0. Let B_ctrl>=0 be the separately reserved majorant for the source changes caused by the accumulated controls. The actual last smallness choice in U17-U18 places these nonnegative geometry/source majorants strictly inside half the COMPLETE eps0 neighborhood. In particular the inherited comparison used here is

    B_xi+B_src <= B_xi+B_src+B_ctrl < eps0/2.      (7.2)

This is the U18 half-reserve in the SAME norm defined in III.1, namely geometry plus BOTH source differences, not a new smallness choice. A006's displayed coarse upper bound involving delta^25 can be larger than the particular majorant used to implement (7.2). One must not replace B_xi in (7.2) by that enlarged displayed bound and infer that the half-reserve still holds. The exact delta^25 summation is retained as a valid estimate; the old actual reserve, rather than that extra enlargement, is used for the present comparison.

The c=0 predictor does not consume B_ctrl. This uses a nonnegative triangle-inequality budget, not the generally false assertion that deleting a control term decreases the norm of a sum with cancellations.

The complete eps0 neighborhood is the original one from C105 Part I/III.1: its fixed complex Q disk, positive sigma_min, source compact with margin, branches, rotated variational/Green neighborhoods and embedding conditions have already been chosen. This argument uses that complete neighborhood, not a scalar eps bound detached from those choices. It does not enlarge eps0 or select a new inverse.

## 3. The actual parameter clearance and predictor geometry are paid

At the old root lambda_* =lambda(t0), C111 gives

    |lambda_*-lambda_seed|<=r_lambda/2,
    t0 |v_lambda|<=r_lambda/8,   v_lambda=lambda'(t0).

The distance to the boundary of the ambient complex radius-2r_lambda ball is at least 3r_lambda/2. Thus directional Cauchy estimates for the ALREADY HOLomorphic W may use this distance, by taking smaller circles and passing to the limit:

    d_lambda>=3r_lambda/2,
    kappa=t0|v_lambda|/d_lambda<=1/12.             (7.3)

For xi(t,lambda)=xi_seed+t W(t,lambda), the common-domain bound and holomorphic division give ||W||<=B_xi/T. Cauchy in t and the actual lambda direction gives

    ||W_t||<=B_xi/[T(T-t0)],
    ||D_lambda W v_lambda||<=B_xi |v_lambda|/(T d_lambda).

The actual v_xi is W+t0 W_t+t0 D_lambda W v_lambda. Hence, for the unchanged affine predictor xi_s=xi_*+s v_xi and R=4t0,

    sup_(|s|<=R) Gnorm(xi_s-xi_seed)
      <= (B_xi/T)[5t0+4t0^2/(T-t0)+4t0 kappa]
      <= B_xi[5/4+1/3+1/12]
      =5B_xi/3.                                  (7.4)

This explicitly pays the total t0 W'(t0) term. It neither differentiates unproved analytic iterates nor substitutes the curved graph at t0+s for the affine predictor. All coordinates, including Q, are retained.

Furthermore, on this same complex disk,

    |lambda_s-lambda_seed|
       <=r_lambda/2+4t0|v_lambda|<=r_lambda.       (7.5)

Thus the source is evaluated inside the SAME ambient complex 2r_lambda ball, with at least r_lambda of remaining parameter clearance. No analyticity radius of the root graph at t0+s is required to evaluate this explicit affine predictor.

## 4. Both actual source differences and the combined half-reserve

For both continued signs, with c_s=0,

    q_s^+-=(1-t_s)q0^+-(lambda_s)+t_s p^+-,
    q_s^+--q0^+-(lambda_s)=t_s[p^+--q0^+-(lambda_s)],
    t_s=t0+s.

Define D_src=sup_(lambda in U)(||p^+-q0^+||_L+||p^--q0^-||_L). Because these differences are exactly linear in t on the original product domain, B_src=T D_src, with suprema interpreted as limits if the disk is open. Equations (7.5) and |t_s|<=5t0<=5T/4 therefore imply

    sup_(|s|<=4t0)
      [||q_s^+-q0^+(lambda_s)||_L
                           +||q_s^--q0^-(lambda_s)||_L]
           <=(5/4)B_src.                         (7.6)

The source may have |t_s|>T; that does NOT assert a section value at this t. It is its explicit polynomial formula, whose actual input norm is bounded by (7.6). The forward small-state hypotheses depend on the geometry and source difference, not on an independent requirement that this affine source's t lie in the section-construction disk.

Combining (7.2), (7.4) and (7.6), in the exact III.1 norm,

    eps_pred <=(5/3)B_xi+(5/4)B_src
             <=(5/3)(B_xi+B_src)<5eps0/6<eps0.    (7.7)

Thus the old COMPLETE small-state forward neighborhood IS paid on the unchanged predictor for |s|<=4t0. In particular there are real predictor segments with 3t0<S<4t0 protected by this old forward geometry/source neighborhood. A006(6.7), when epsilon_geo is the corresponding geometry component of this complete common reserve, is no longer the adopted first open arrow.

If a separately chosen smaller physical norm/chart radius is desired, it must be compared with its own norm conversion; (7.7) specifically pays the original common neighborhood. We make no claim that every optional explicit sufficient CFIE or radialization inequality in A004 has separately passed. Those more conservative extra guards are unnecessary for using the already proved complete C105 forward theorem on (7.7).

## 5. Fixed smaller positive-width full norm from the paid old operators

Choose ONE fixed smaller output width H_f<H_infty in the jointly permitted old positive-width range, with H_f-D(Q)>=sigma_min'>0 for Q in the same protected disk; retain the old strict source and pole margins. No new large width or critical-endpoint claim is made. Put sigma_s=H_f-D(Q_s), p=1/4. Use the normalized Y_l0 convention

    ||f||_Y^2=sum_(l>=0) exp(2H_f l)(l+1)^(1/2)|f_l|^2.

All l including zero occur. On the real slice Y is regarded as a real Banach space. The complexification is for holomorphic bounds only.

C105 III.2 U2-U3 and IV.1 supply the COMPLETE actual outgoing transfer

    K_s=Q_s^-N M_1,s^(1/2) E_s Q_s^-1/2 M_Q,s^-1/2,
    E_s=Tr_(B_s) P_(A_s),

uniformly on A_(sigma_s)^p and at p+4. The p+4 passage uses the corrected conormal signature A_(H_f)^(17/4) -> A_(H_f)^(13/4), not an undifferentiated p input. U2's rotated variational inverse, pole disks and finite twelve-derivative coefficient estimates are protected by (7.7). The complex Q phases are diagonal unitary factors in norms; finite low Hankel denominators and the complete high tail remain inside the original Q disk.

The exact rearrangement is

    E_s=M_1,s^-1/2 Q_s^N K_s Q_s^1/2 M_Q,s^1/2. (7.8)

Q_s^N is an isometry in absolute norm from A_(sigma_s)^p to A_(H_f)^p, since H_f+log|Q_s|=sigma_s. The scalar Q_s^1/2 has magnitude |Q_s|^1/2. Every M multiplier is the actual meridian factor. There is no input/output t rescaling.

The X_L source derivative estimate on the OLD fixed larger compact gives bounded trace maps

    T_A,s:X_L -> A_(sigma_s)^p,
    T_B,s:X_L -> A_(H_f)^p.

The same assertion at p+4 follows from the source's finite derivative bounds on that compact; the compact was chosen before eps0. No real H1-to-analytic inference is involved. Denote their original uniform bounds by C_A,C_B, the two multiplier bounds in (7.8) by C_MQ,C_M1, the full K bound by C_K, and Qmax=sup|Q_s|<1. The physical total trace operator is M_s=T_B,s-E_s T_A,s, so

    ||M_s q||_Y <= C_F ||q||_L,
    C_F=C_B+C_M1 C_K Qmax^(1/2) C_MQ C_A.         (7.9)

This derives the full analytic-output bound from the actual old forward/source maps. The constants are the finite uniform constants of the already fixed complete neighborhood; no CFIE radius or new inverse is supplied as an assumption. The normal formulas in C105 IV.1 retain (Q sqrt J_Q)^-1, J_1^-1/2 and both actual areas, and bound their p+3 spaces. At both poles the same removed divided differences and fixed pole disks apply. U4-U7 keep the means, the whole source/phase columns and all high/low couplings. Thus none of those factors was dropped to obtain (7.9).

Let B_0=sup_(lambda in the old parameter compact)||q0^+(lambda)||_L, finite for the actual regular templates. Since chi_* is real,

    ||Rpred(s)||_Y <= B_Y,
    B_Y=[exp(4t0|omega|)/|zeta_*|]
                                  C_F [B_0+(5/4)B_src],         (7.10)

where omega=chi'(t0). This is the shared raw normalized residual e^(-i chi_s) M_s q_s^+/zeta_*. The minus family is used for the complexified real estimates but is not substituted for the physical outgoing plus field.

The source values and derivatives required in A006's actual boundary Green formula are likewise bounded by this same X_L compact with its reserved margin. Its conormal includes j_A and its test wave is the full regular solid mode. Hence its coefficient formula remains an exact representation of the current field. Here (7.8)-(7.10) sum the all-degree propagation directly; it is unnecessary to claim that an arbitrary independently chosen A004 tuple (eta,L0,L1,H_e,A) has passed. Both are old methods, and the actual current applicability of the C105 route is now paid.

Norm holomorphy into the fixed Y follows from C105 IV.3's complex-center fixed-space construction and overlap uniqueness, or the same local variational resolvent and analytic compositions on the protected compact. The varying sigma_s above is a norm-estimate device, never claimed to be a holomorphic scalar. The strict reserve in (7.7) and parameter clearance in (7.5) give a neighborhood of the closed predictor disk for these maps.

The real material chart and once-only center are C105 Part V and A003: both full walls remain in their real geometric neighborhood, the source compact survives the synchronized translation, volume stays nonzero, and only the scattered field is outgoing. For real s the centering phase preserves the residual norm; its effect on a fixed real core map is still included as in A003. A complex centered bound, if used, also includes the bounded analytic center phase and is not silently equated to the raw one.

## 6. Paid finite Q3 bound, unpaid useful signed return

Rpred(0)=Rpred'(0)=0 at the actual old root and tangent. For R=4t0, the complete holomorphic map just established and (7.10) give the exact remainder bound

    ||Q3(s)||_Y <= B_Y/[R^3(1-|s|/R)],  |s|<R.   (7.11)

This is A005's coefficient estimate, now with its domain paid through the original complete forward neighborhood. It concerns exactly the third physical derivative in A003, including P_A[g3] and all mixed wall/source/phase terms. It is not only the direct third derivative of the source. All norms are at the fixed smaller positive H_f.

For the actual old real compatibility map K_* and invertible G_* at a common permitted width, the signed base identity K_* Q2=(t0/2)G_* lambda''(t0) gives the EXACT finite old-core demand

    a_req(S):=t0^-1 G_*^-1 K_* Rpred(S)
       =(S^2/2)lambda''(t0)
                          +(S^3/t0)G_*^-1 K_* Q3(S).          (7.12)

This demand is only the correction predicted by the old linear core coordinates, not an actual nonlinear correction at the changed geometry. Its cubic part has the honest unsigned bound

    ||a_req(S)-(S^2/2)lambda''(t0)||
      <= [(S/R)^3/(1-S/R)] ||G_*^-1 K_*|| B_Y/t0. (7.13)

No favorable sign, cancellation with the quadratic term, small factor t0, or full real recovery follows from (7.13). The full cubic mixed identity and exact flux constraints in A003 remain, and the changed current columns/whole moving-wall return must still be used in any finite correction. The lead's secant beta factor is not present in this affine predictor and has not been used.

**Exactly one remaining first open arrow:** obtain a useful signed bound for the complete demand (7.12), with the actual finite changed-geometry/real-recovery error controlled, that fits the remaining true source and chart budget for some 3t0<S<4t0. In the old core coordinates its first size comparison is

    ||G_*^-1 K_*[S^2 Q2+S^3 Q3(S)]||
                                     < t0 B_core(S),          (7.14)

where B_core(S) is the actual remaining allowance from the full source/geometry/width/flux correction budget, including the predecessor's R_x r_chart restriction. It is not a freely supplied constant. Even (7.14) alone would not be a nonlinear recovery theorem; the current derivative, range, flux and remainder bounds must realize that allowance. Neither a favorable bound for (7.12) nor such realization has been proved here. This is missing useful quantitative correction, not a physical obstruction or an artificial unscaled 1/t0 impossibility claim.


## 8. Endpoint-estimate versus smaller-output clarification

Keep the OLD uniform-estimate width interval exactly as written in C105 III.1, H>=H_infty. To implement section 5 without extending that interval, take H_g=H_infty and sigma_g(s)=H_g-D(Q_s) in (7.8)-(7.9) and in the definitions of C_A,C_B,C_MQ,C_M1,C_K. These are estimates in A_(H_g)^p supplied by the original endpoint theorem on the original E_(H_g) geometry ball. Then restrict contractively to the requested fixed Y=A_(H_f)^p, H_f<H_g. Thus the same B_Y in (7.10) bounds the smaller output.

For norm holomorphy and parameter Cauchy, use only the fixed smaller H_f, through C105 IV.3 with an actual positive spare delta between H_f and H_g. The local sigma_c there is fixed at a complex center and its reserved terminal width remains below H_g. This proves local norm holomorphy into Y; overlap uniqueness identifies the actual forward map throughout the protected predictor disk. The endpoint uniform bound and the smaller-width holomorphy together justify (7.11).

Accordingly, the appearances of H_f as the estimation width of U2-U3 in section 5 should be read using this endpoint-then-restriction implementation. No uniform theorem below its stated width interval is imported, and no norm-holomorphy assertion at an unreserved critical endpoint is needed. This clarification preserves the preceding draft and does not change its paid predictor budget or its final open signed-return arrow.


# Part I-A. Endpoint norm interface

Let H_g=H_infty be the OLD allowed endpoint estimate width, p=1/4, R_d=4t0. Use A007 section8: the actual complete E_s transfer and source traces are uniformly bounded at H_g on every complex predictor-disk point by the SAME C105 domain estimates. Thus the actual pulled residual coefficients f_l(s) satisfy

    sup_(|s|<R_d) sum_l exp(2H_g l)(l+1)^(1/2)|f_l(s)|^2 <= B_Y^2.

The smaller positive-width local parameter holomorphy from the actual pulled exterior problem implies that each f_l is holomorphic; coefficient evaluation is a bounded functional in that smaller space. No arbitrary L2-to-analytic inference is used. The endpoint uniform bound is supplied by the all-mode forward estimate, not inferred from coefficientwise analyticity.

Fix any r<R_d. For P_N f=(f_0,...,f_N), its finite-dimensional Cauchy coefficient r_n^(N) on the circle |s|=r satisfies, in the endpoint weighted Euclidean norm,

    ||r_n^(N)|| <= (1/(2pi)) int ||P_N f(r exp(i theta))|| r^-n dtheta
                  <= B_Y r^-n.

Coefficients are consistent as N grows. Monotone convergence of their nonnegative weighted square sums produces r_n in Y_Hg with ||r_n||<=B_Y r^-n. Taking r increasing to R_d yields ||r_n||<=B_Y R_d^-n. For every S<R_d the series sum_n r_n s^n converges uniformly in Y_Hg on |s|<=S by its geometric majorant. Each coordinate is the ordinary Taylor series of f_l and hence equals the actual residual coefficient. The resulting Y_Hg vector therefore is the actual residual, not a separately constructed solution. The norm-convergent power series proves holomorphy in the ENDPOINT norm along this ONE predictor curve.

At the exact anchor f(0)=f'(0)=0, so r_0=r_1=0, r_2=Q2 and

    ||Q3(s)||_(Y_Hg)<=B_Y/[R_d^3(1-|s|/R_d)].

Consequently the old K may be applied at H_g if that is its previously paid domain. A bound merely in a smaller H_f cannot by itself feed an H_g-domain K; this argument pays that interface using BOTH the genuine endpoint uniform bound and the coefficientwise holomorphy. It does not prove holomorphy of an arbitrary normalized operator family, make a new inverse, improve its index or remove the delta^-15/delta^-40 geometric iteration losses. All current full constant/source/geometry obligations remain.

If the premise of a uniform endpoint bound failed at even part of the complex predictor disk, this upgrade would be unavailable. Both reviewers are asked to check that concrete premise from the original C105 forward domains, not accept it from this abstract lemma.



# Part I-B. Full physical affine jets, charts and source

## 1. Spaces, chart and the exact source

For h>0 use the REAL conjugation-symmetric Laurent meridian space of functions holomorphic on a neighborhood of the closed annulus exp(-h)<=|w|<=exp(h), with norm max_(0<=j<=12) sup |partial_w^j Phi|. Restrict to a fixed smaller annulus when a boundary-continuous Banach completion is needed. The input includes the entire Laurent series, its constant and radial means, Q, and real u,chi (and the two real c coordinates if testing augmented variations). A gauge is a fixed affine constraint on this complete space, not removal of physical normal means. A concrete linear predictor in these coordinates is

    Phi_s=Phi_*+s psi, Q_s=Q_*+s q,
    u_s=u_*+s alpha, chi_s=chi_*+s omega, t_s=t0+s,
    c_s=0.                                                   (3.1)

Here (psi,q,alpha,omega) is the old derivative in THIS uncentered chart. If supplied jets were centered, first compose the actual inverse chart/centering map and differentiate it; do not substitute its components unchanged into (3.1). Q is the modulus coordinate here, not log Q. Means are included in psi and q; no zero-volume condition is imposed.

Use normalized zonal harmonics and the complete output

    Y_H=A_H^(1/4)(C), ||g||^2=sum_(l>=0)e^(2Hl)(l+1)^(1/2)|g_l|^2,

regarded as a real space. All statements involving K_* additionally require H and the full old norm/normalization domain in C114 DEFINITIONS. A small-width Y_rho from a collar is not automatically this Y_H. The source space can be the fixed finite span_C{m,h,p,r1,r2}, with its actual entire-field sup norm on a stated complex ball. This is finite dimensional in incidence, not a truncation of p, the response, the wall, or its angular tail. Physical parameters and controls remain real; complex parameters are used only to estimate analytic continuations of actual real solves.

Let P_A be the complete outgoing exterior Dirichlet solver, and W_A f=f+P_A[-f|A]. Put

    V_s=exp(-i chi_s)U_{A_s}[I_s]/zeta_*=W_{A_s} f_s,
    f_s={ (1-t_s)(m+zeta_s h)+t_s exp(-i chi_s)p
                              +zeta_s sum_j c_j(s) r_j }/zeta_*.
                                                               (3.2)

zeta_*=u_*+i/10 is fixed and nonzero. This equality is linearity of the CURRENT solver, so every phase derivative is paid. In particular f_s, not I_s alone, is differentiated below. The material boundary is the entire A_s and the residual is R_s=V_s composed with the entire B_s. B_s is in A_s's fluid. The scattered part V_s-f_s is outgoing; on an enclosing sphere its total trace obeys the complete nonhomogeneous condition (partial_r-Lambda_out)V_s=(partial_r-Lambda_out)f_s.

For clarity, all nonzero source partials through third order in the independent coordinates, apart from the value, are

    zeta_* f_u=(1-t)h+sum c_j r_j,
    zeta_* f_t=-(m+zeta h)+exp(-i chi)p,
    zeta_* f_chi=-it exp(-i chi)p,
    zeta_* f_cj=zeta r_j,
    zeta_* f_ut=-h,       zeta_* f_ucj=r_j,
    zeta_* f_chi,t=-i exp(-i chi)p,
    zeta_* f_chi,chi=-t exp(-i chi)p,
    zeta_* f_chi,chi,t=-exp(-i chi)p,
    zeta_* f_chi,chi,chi=it exp(-i chi)p.              (3.3)

All symmetric permutations are included; every other second/third source partial is zero. Geometry-source mixed derivatives are NOT zero because W_A and evaluation change.

For an arbitrary C3 real source path define g=m+zeta h, a=exp(-i chi), and c-vector components c_j. The numerators of f1,f2,f3 are the sums of the following complete terms:

    auxiliary1=(1-t)u' h-t'g,
    auxiliary2=(1-t)u'' h-2t'u'h-t''g,
    auxiliary3=(1-t)u'''h-3t'u''h-3t''u'h-t'''g;

    plane1=a(t'-i chi't)p,
    plane2=a[t''-2i chi't'-(i chi''+(chi')^2)t]p,
    plane3=a[t'''-3i chi't''-3(i chi''+(chi')^2)t'
                         +(-i chi'''-3chi'chi''+i(chi')^3)t]p;

    control1=sum (zeta c_j'+u' c_j)r_j,
    control2=sum (zeta c_j''+2u'c_j'+u''c_j)r_j,
    control3=sum (zeta c_j'''+3u'c_j''+3u''c_j'+u'''c_j)r_j.
                                                               (3.4)

For (3.1), these reduce exactly to the three formulas in A001. In particular f3=exp(-i chi)(-3omega^2+i omega^3 t)p/zeta_*: the auxiliary part has no third derivative, but its lower derivatives still force V1,V2 and the geometric terms in V3.

## 2. Both moving embeddings, chart acceleration and poles

The embedding is formed by the linear real combinations of Phi_s(r exp(i theta)) and Phi_s(r exp(-i theta)) specified in packet002. The horizontal meridian coordinate is [Phi_s(w+)-Phi_s(w-)]/(2i), multiplied by cos phi,sin phi; the axial coordinate is their half-sum. This expression has no apparent sin(theta) denominator.

For the inner wall write w=Q_s exp(plus/minus i theta), e=exp(plus/minus i theta). Along (3.1) each of its two evaluated functions has derivatives

    d1=psi(w)+q e Phi_s'(w),
    d2=2q e psi'(w)+q^2 e^2 Phi_s''(w),
    d3=3q^2 e^2 psi''(w)+q^3 e^3 Phi_s'''(w).        (3.5)

Apply the same half-sum/difference to obtain inner vectors A1,A2,A3. They need not vanish at orders two and three although the INPUT path is affine. On the outer wall w=exp(plus/minus i theta) is fixed; B1 is the linear embedding of psi and B2=B3=0. These facts concern this precise uncentered Phi,Q chart only.

For a nonaffine chart path, replace (3.5) by the full composition derivative. If F_s=Phi_s(w_s), then

    F3=Phi_(sss)+3Phi_(ss,w)w'+3Phi_(s,ww)(w')^2
       +Phi_(www)(w')^3+3Phi_(s,w)w''
       +3Phi_(ww)w'w''+Phi_w w'''.                  (3.6)

The analogous first/second compositions are used as well. This covers the actual quadratic predictor and any chart change; no finite normal speed is identified with a finite displacement.

Regularity at both poles follows from the even axial and odd horizontal expansions in theta near 0 and pi, together with the original analytic meridian symmetry. Use regular local charts on S2 to differentiate the full embedding at a pole. No derivative formula below divides by sin(theta).

## 3. All normal and area derivatives

In any fixed oriented reference chart let N_s be the vector area density and j_s=|N_s| on real walls, n_s=N_s/j_s. For tangent reference vectors, N is the cross product of the two embedding derivatives divided by the fixed reference area if using dOmega. Its derivatives are exactly

    N_j=sum_(r=0)^j binom(j,r) (partial_1 X_r) cross (partial_2 X_(j-r)),
                                                           j=0,1,2,3,

with the fixed reference factor understood. Thus

    j1=(N.N1)/j0,
    j2=(N1.N1+N.N2-j1^2)/j0,
    j3=(3N1.N2+N.N3-3j1 j2)/j0,
    n1=(N1-j1 n)/j0,
    n2=(N2-j2 n-2j1 n1)/j0,
    n3=(N3-j3 n-3j2 n1-3j1 n2)/j0.                 (3.7)

For complex parameters dot products are bilinear and the square root is its proved continuation from positive real j; no pointwise complex conjugation is used. Orientation remains material-outward by the explicit nesting hypothesis and continuous positive geometry margins. (3.7) is used for EACH wall and retains its actual area. At real points j1/j0=H h+div_surface T for velocity h n+T, H=div_surface n.

## 4. Complete outgoing PDE derivatives

At the current s let Vj denote the j-th Eulerian parameter derivative of V, with spatial derivatives at fixed physical points and fluid-side traces at A_s. Pulling to a fixed truncated exterior justifies differentiation; the field derivative is then obtained after subtracting material transport. No common solid interior is used. Differentiate V_s(a_s)=0. With P=P_A and W=W_A,

    V1=W[f1]+P[g1],
    g1=-grad V.A1;

    V2=W[f2]+P[g2],
    g2=-2grad V1.A1-D^2V[A1,A1]-grad V.A2;

    V3=W[f3]+P[g3],
    g3=-3grad V2.A1-3D^2V1[A1,A1]-3grad V1.A2
          -D^3V[A1,A1,A1]-3D^2V[A1,A2]-grad V.A3. (3.8)

Each g_j is prescribed on the current whole inner wall. The incident derivative is f_j; only the corresponding scattered remainder is outgoing. These recursions follow from the exact inner trace chain rule and outgoing uniqueness, not from freezing P_A. In particular V1,V2 on their right sides already contain the derivatives of that solver and of all actual sources. At a fixed sphere the j-th equation has incident right side (partial_r-Lambda_out)f_j.

The entire outer material traces are

    R1=Tr_B V1+grad V.B1,
    R2=Tr_B V2+2grad V1.B1+D^2V[B1,B1]+grad V.B2,
    R3=Tr_B V3+3grad V2.B1+3D^2V1[B1,B1]+3grad V1.B2
          +D^3V[B1,B1,B1]+3D^2V[B1,B2]+grad V.B3. (3.9)

All contractions are evaluated on the same current B. Decomposing B1 into normal and tangential parts gives the actual trace-transport terms; they do not vanish off zero. For example at any wall the PDE gives V_nn=-H V_n-(Delta_surface+1)(V|wall). On the inner wall the last trace is zero; on B it is R and remains. Thus (3.8)-(3.9) include the C112 off-zero term -h_B^2(Delta_B+1)R and all of its differentiated third-order contributions without treating B as a zero wall during prediction.

B's separate actual total field is U_B[f]. On its exterior, V-U_B[f]=P_B[R]. Hence V_n|B=(U_B[f])_n+T_B R, with the true physical DtN T_B. Higher differentiation retains its moving operator and R. There is no evaluation of U_B in B's solid.

## 5. Calibration and the useful third-order compatibility test

Let X(t) be the actual old graph in this chart, v=X'(t0), a=X''(t0), b=X'''(t0), J=R_X at the anchor. R_tt=0 at fixed X. Differentiation of the zero identity gives

    Jv+R_t=0,
    Q2=(1/2)R_XX[v,v]+R_Xt[v],  Ja+2Q2=0.         (3.10)

At a full zero the geometry differential is -E(a0 h_A)+b0 h_B for actual real speeds, since both tangential traces vanish. With the EXACT OLD F,T,K of packet002, F(b0 h_B)=0 and

    T^-1 F[-E(a0 h_A)]=(h_A,0),

so K R_xi=0 for allowed complete geometric directions. Differentiating the stipulated full augmented section gives K R_lambda=-t0 G. Consequently KQ2=(t0/2)G lambda'' is an OLD consequence. No K derivative is taken and no i is commuted through K.

The next old derivative gives a more discriminating identity. Put

    Hmix=R_XX[v,a]+R_Xt[a].

Then for the LINEAR predictor (3.1),

    Rpred'''(0)=-Jb-3Hmix,
    KQ3(0)=(t0/6)G lambda'''-(1/2)K Hmix.           (3.11)

Indeed the third total derivative of R(X(t),t) is Jb+3Hmix+R_XXX[v,v,v]+3R_XXt[v,v]=0; the last two terms are exactly Rpred'''(0). Thus (C2) alone does NOT carry an O(t0) pairing to cubic order. The required next actual coefficient is the paired mixed physical Hessian Hmix, including both walls and source acceleration. (3.8)-(3.9) give its complete physical content by polarization. Its value is not asserted nonzero or large.

For the quadratic predictor X_*+sv+s^2 a/2, the cubic coefficient is instead -Jb/6, and its fixed K pairing is (t0/6)G lambda'''. This is another OLD jet identity, not a finite remainder estimate; the fourth derivative or an actual modulus of continuity of its full third derivative would be needed for a useful higher-order interval. No fourth-order bound is silently imported.

One source-specific portion of the cubic pairing can be paid exactly. Write fP=exp(-i chi_*) M_*p/zeta_*. The old zero relation gives R_t=fP/(1-t0). From (3.10) and the old source-column sign,

    K fP=t0(1-t0)G lambda',   K(i fP)=G e_chi.

Therefore the direct source term in Tr_B W[f3] obeys

    K M_*f3=t0 G[-3omega^2(1-t0)lambda'+omega^3 e_chi]. (3.12)

This exact O(t0) algebra concerns that one actual source term at the anchor. The remaining cubic wall/response terms in (3.8)-(3.9), and the change of fP along a finite predictor, remain. No inference that K commutes with i was used: K(i fP) was obtained from the actual phase column -it0 fP.

## 6. Exact cubic remainder and all constants/means

On a segment where (3.9) is continuous in the SAME Y_H, the fundamental theorem of calculus three times gives

    Rpred(s)=s^2 Q2+s^3 Q3(s),
    Q3(s)=(1/2) integral_0^1 (1-r)^2 R3(rs) dr,
    ||Q3(s)||_YH <= (1/6) sup_(r between 0 and s)||R3(r)||_YH.
                                                               (3.13)

At s=0 use Q3(0)=R3(0)/6. This formula includes the degree-zero harmonic; no projection is performed. If applying K, use exactly its fixed real bounded action on this integral, after domain membership is established. The leading finite source restoration is the full signed K(s^2 Q2+s^3 Q3)/t0, not a separate norm of one source product.

The complete flux identity is also a cubic check. With b_s=n_B dot grad V_s and dS_s=j_s dOmega,

    integral_B Im(conj(R_s)b_s)dS_s=0.               (3.14)

This follows by Green's identity on the genuine shell B_s\A_s; the whole inner trace is zero and the Helmholtz coefficient is real. At the predictor's base R=R1=0, its second and third derivatives imply respectively

    integral Im(conj(Q2)b0)dS0=0,
    integral Im{conj(Q3(0))b0
                 +conj(Q2)[b1+(j1/j0)b0]}dS0=0.    (3.15)

Here b1=n1.grad V+n.grad V1+n.D^2V[B1], an ACTUAL material derivative, and j1/j0 is from (3.7). This is not the same as imposing a frozen mean on Q3. It does not bound a dropped real constant without a separate nonzero actual flux coefficient. Both Laurent means and Q survive (3.1),(3.5), and (3.15) supplies no license to delete them.

## 7. Once-only actual center through third order

This calculation has deliberately stayed uncentered. Recover z(s)=M(s)/Vol(s) from the true inner material. With its embedding a_s and vector area N_s,

    Vol=(1/3) integral a.N dOmega,
    M=(1/2) integral a_3^2 N_3 dOmega.              (3.16)

These are divergence identities. Differentiate them by the full binomial/multinomial product rule using A1,A2,A3,N1,N2,N3. In particular every area derivative remains. From M=z Vol,

    z'=(M'-z Vol')/Vol,
    z''=(M''-z Vol''-2z' Vol')/Vol,
    z'''=(M'''-z Vol'''-3z' Vol''-3z'' Vol')/Vol.   (3.17)

The current centered wall then has zero moment and the correct first derivative Vol^-1 integral x3 h dS. There is no (x3-z) integrand in already centered coordinates. The two walls become a_s-z(s)e3 and b_s-z(s)e3, and the actual field/source become exp(-iz)V_s(x+z e3), exp(-iz)f_s(x+z e3). The plane is unchanged. With D=partial_3-i, the field's third parameter derivative is

    exp(-iz)[ V3+3z'D V2+3(z''D+(z')^2D^2)V1
                          +(z'''D+3z'z''D^2+(z')^3D^3)V ]

at x+z e3; the same identity holds for its source. No independent center control is added. Along the translated pulled outer wall, exactly

    Rcen(s)=exp(-iz(s))Rpred(s),
    Rcen'''=exp(-iz)[R3-3iz'R2+(-3iz''-3(z')^2)R1
                                +(-iz'''-3z'z''+i(z')^3)R]. (3.18)

At the anchor its cubic coefficient is exp(-iz0)[Q3(0)-iz'0 Q2]. The strong trace NORM of the finite residual is unchanged for real s, but a fixed real compatibility map cannot ignore the changed phase. All compatibility calculations above are therefore in the shared uncentered frame. Centering does not reset widths or budgets.



# Part II. Linked real-source complete moving-wall return

## 4. Finite source and changed-geometry decomposition before choosing a path

Put P_xi=e^{-i chi*}M_xi p/zeta*, H_xi=M_xi h/zeta*, and

    Z_xi=M_xi[d(m+zeta* h)+t0 e^{-i chi*}p]/zeta*.

For real phi=chi-chi*, delta u=u-u*, define beta=(1-t)/d and alpha=t e^{-i phi}-beta t0=a_alpha+i b_alpha. Direct substitution in (2.2) gives

    R=beta Z_xi+alpha P_xi+(1-t)delta u H_xi.             (4.1)

Only Z_* is zero. Since K is real-linear, the exact return is

    KR=beta KZ_xi+a_alpha KP_xi+b_alpha K(iP_xi)
                                    +(1-t)delta u KH_xi.

Equations (3.2),(3.6),(3.8) imply

    K(iP_*)=G e_chi, KH_*=-t0 G e_u/d,
    R_t|*=P_*/d, KP_*=t0 d G lambda'.                   (4.2)

For s=t-t0, Delta P=P_xi-P_*, Delta H=H_xi-H_* the whole finite return is

 KR/t0=G{[s+d t(cos phi-1)]lambda'
               -(t/t0)sin phi e_chi-beta delta u e_u}
       +[beta KZ_xi+a_alpha KDelta P+b_alpha K(iDelta P)
                                     +(1-t)delta u KDelta H]/t0. (4.3)

No i is moved through K. The second line is essential under source/geometry variation.

For any real row ell and legitimate finite test row psi on the complete normalized output,

    ell Kg=psi Fg+(ell pi_c-psi T)T^-1Fg.                (4.4)

Thus the error is at most ||ell pi_c-psi T|| ||T^-1|| ||Fg||, with full input-tail/control dual norm and complete physical forcing. The multipliers in F can bring high raw coefficients into a finite row. No finite signed certification is claimed from a truncated forcing.

## 5. Corrected same secant, checked coefficient by coefficient

Set U=u'(t0), C=chi'(t0), v_xi=xi'(t0), and

    J0=[d(m+zeta* h)+t0 e^{-i chi*}p]/zeta*,
    J1=[d U h+(d^-1-i t0 C)e^{-i chi*}p]/zeta*.

The path parameter z is not the barycenter. For real z>=0 set

    w=t0+(d^-1-i t0 C)z, q=|w|,
    t=q/(d+q), beta=1/(d+q),
    u=u*+Uz, phi=-arg w, chi=chi*+phi.                   (5.1)

The real part of w is positive. At z=0, d+q=1, so beta(0)=1 and t(0)=t0. Exactly,

    1-t=d beta, t e^{-i phi}=beta w.

In beta(J0+zJ1), the normalized m,h,plane coefficients are respectively

    beta d/zeta*, beta d(zeta*+Uz)/zeta*,
    beta e^{-i chi*}w/zeta*.

They equal all three coefficients in (2.2). Hence

    R(xi,lambda(z),t(z))=beta M_xi[J0+zJ1],
    I(z)=e^{i chi(z)}zeta* beta(J0+zJ1).                (5.2)

The plane coefficient in the physical I is beta e^{i phi}w=beta q=t, and the auxiliary factor is d beta=1-t. This independently repairs both the raw and physical sources.

The rejected beta_old=d/(d+q) equals 1-t, equals d at zero, and would multiply the correct entire residual by d. A zero-residual check hides that error. The beta repair changes finite residual and cost multipliers by 1/d relative to those old printed right sides; it changes no t,u,phi path.

The actual first jet is t'=1,u'=U,chi'=C. Since M_*J0=0, differentiating (5.2) at fixed walls and comparing with the old graph tangent gives

    M_*J1=-D_xi R v_xi.

Therefore

    R_frozen(z)=-beta z D_xi R v_xi,
    K R_frozen(z)=0.                                  (5.3)

This is an exact compatibility cancellation for frozen walls, not a full zero residual or a cancellation on moving walls.

## 6. S4: whole moving-wall integral and physical derivative contents

Use the SAME affine geometry xi_z=xi*+z v_xi, on its actual lawful domain. Set

    Z(z)=M_xi_z J0, L(z)=M_xi_z J1, Fsec(z)=Z(z)+zL(z).

These are complete re-solved inner exterior fields and current outer traces. Z(0)=0 and Z'(0)+L(0)=0. Twice using the fundamental theorem of calculus yields

    Fsec(z)=z^2 integral_0^1[(1-r)Z''(rz)+L'(rz)]dr,
    R_sec(z)=beta(z) Fsec(z).                         (6.1)

This is the full S4 integral. It retains the changed-geometry old-source response.

Let V^j=W_Az[Jj] for j=0,1. Let A_k,B_k denote actual kth embedding derivatives, including modulus evaluation. Eulerian derivatives at fixed spatial points obey

    V^j_1=P_A[-grad V^j . A_1],
    V^j_2=P_A[-2grad V^j_1 . A_1
                  -D^2 V^j[A_1,A_1]-grad V^j . A_2].

Consequently

    L'=Tr_B V^1_1+grad V^1 . B_1,
    Z''=Tr_B V^0_2+2grad V^0_1 . B_1
                       +D^2 V^0[B_1,B_1]+grad V^0 . B_2. (6.2)

Straight Phi,Q coordinates do not imply A_2=0. The complete contractions retain off-zero outer tangential transport and surface derivatives. All derivatives are fluid-side on current walls; normal/area branches and both poles remain (2.1).

For the remainder, differentiation of the same boundary identity gives

 V^j_3=P_A[-3grad V^j_2 . A_1-3D^2 V^j_1[A_1,A_1]
            -3grad V^j_1 . A_2-D^3 V^j[A_1,A_1,A_1]
            -3D^2 V^j[A_1,A_2]-grad V^j . A_3].

Z''' is its B trace plus the six outer terms with plus signs:
3grad V^0_2.B_1, 3D^2 V^0_1[B_1,B_1], 3grad V^0_1.B_2,
D^3 V^0[B_1,B_1,B_1], 3D^2 V^0[B_1,B_2], grad V^0.B_3.
L'' is the second formula (6.2) with superscript 1. The fixed sources have no z derivatives; the full raw derivatives additionally differentiate beta. In particular beta'(0)=-1/d, R_sec''(0)=Fsec''(0), and

    R_sec'''(0)=Fsec'''(0)-6 Qsec/d,
    Qsec=Z''(0)/2+L'(0).                             (6.3)

No incident-only third derivative replaces this PDE recursion.

## 7. Re-derived whole graph jet and signed finite return

From q^2=(t0+z/d)^2+t0^2 C^2 z^2,

    q'(0)=1/d, q''(0)=t0 C^2,
    T2:=t''(0)=t0 d C^2-2/d,
    u_z''(0)=0, chi_z''(0)=-2C/(t0 d).                (7.1)

For the last identity differentiate phi=atan[t0 C z/(t0+z/d)]. Compare with the actual graph X(t(z)), which has the identical full first jet and identically zero residual locally. Its geometric acceleration is xi''+T2 v_xi and source acceleration lambda''+T2 lambda'. The predictor's geometric acceleration in xi coordinates is zero and its source acceleration is (0,-2C/(t0 d)). All common second-chain-rule terms cancel. By (3.5),(3.6),

    KQsec=(t0/2)G[lambda''+T2 lambda'+2C/(t0 d)e_chi].

Equivalently,

    V2:=G^-1KQsec/t0
       =lambda''/2-U/d e_u+C/t0 e_chi
                                 +(t0 d C^2/2)lambda'. (7.2)

This is re-derived with beta(0)=1; it is not inherited from the wrong identity. All graph derivatives are actual, unevaluated quantities.

Subtract Qsec from the integral in (6.1). Define

 E_ret(z)=integral_0^1 r integral_0^1 G^-1K
             [(1-r)Z'''(theta r z)+L''(theta r z)]dtheta dr.

Then exactly

    delta lambda_lin=G^-1KR_sec/t0
                    =beta z^2[V2+(z/t0)E_ret(z)].        (7.3)

Every high/low term of (3.3) and physical derivative of section 6 remains in this expression. At z=rho t0,

 delta lambda_lin=beta rho^2[
       t0 C e_chi+t0^2(lambda''/2-U/d e_u)
        +(t0^3 d C^2/2)lambda'+rho t0^2 E_ret(rho t0)].  (7.4)

Thus C/t0 in V2 is not an unscaled physical divergence. Neither C, U nor the signed combination is asserted nonzero. Source-only cancellation (5.3) supplies no sign of (7.3).

## 8. Source bounds and complex/endpoint exceptions after repair

The entire regular-mode plane-integral representation gives |j_l(|x|)P_l(x3/|x|)|<=e^R on the complex Euclidean ball |x|<=R. This follows by integrating exp(i x.omega)P_l(omega3)/(4pi i^l) on the real sphere and using |P_l|<=1. It includes polar values. Hence for fixed R,

    M0(R)=e^R/|zeta*| [d(|H0(a)|+|zeta*||H3(a)|)+t0],
    M1(R)=e^R/|zeta*| [d|U||H3(a)|+D],
    D=sqrt(d^-2+t0^2 C^2),                            (8.1)

bound J0,J1 respectively. These are actual source coefficients, not assumed analytic response bounds.

For real z>=0, q>=t0+z/d, so beta<=1/(1+z/d). Consequently the corrected normalized incident obeys the uniform bound

    ||beta(J0+zJ1)||_ballR
       <=beta(M0+zM1)
       <=(M0+zM1)/(1+z/d)<=max(M0,d M1).              (8.2)

The physical incident bound is |zeta*| times this, since chi is real. This is a paid source inequality on a specified fixed ball, with symbolic actual constants. It gives no inverse, geometry clearance, u-coordinate compact or useful return budget.

For complex |z|<=r, the polynomial source J0+zJ1 is bounded by M0+rM1 without choosing a complex phase. Its geometry response can therefore be estimated on its guarded geometry disk independently of physical phase branches. To claim a complex bound for the RAW source itself requires a branch q(0)=t0 and a verified b_beta=inf|d+q|>0; then ||beta(J0+zJ1)||<=(M0+rM1)/b_beta. To bound the complex physical I additionally requires its actual e^{i chi} factor on that phase chart. No such phase factor is silently bounded by one off the real axis.

For C!=0 the two zeros of q^2 are distinct:

    z=-t0/(d^-1+i t0 C), -t0/(d^-1-i t0 C).

They are simple and q has branch singularities there. For C=0 the radicand is the PERFECT SQUARE (t0+z/d)^2. Its continuation from zero is q=t0+z/d; the zero at -t0 d is not a square-root singularity. Then phi=0 and beta=1/(1+z/d), with a possible pole at -d. None of these observations alone excludes a neighborhood of a finite positive real segment.

Direct differentiation gives phi'=t0^2 C/q^2 and |phi|<=atan(t0 d|C|) for z>=0. As z tends to infinity,

    beta z ->1/D, (1-t)u ->d U/D.                     (8.3)

The actual physical incident tends to p+e^{i chi_infty}(d U/D)h. Thus for U!=0 this particular source path retains an auxiliary load and leaves any bounded u compact. For U=0 that objection disappears. Neither exception proves lawful geometry or a zero at t=1. An unbounded uncentered affine coordinate by itself is also not a proof of physical degeneration, since a translation may be removed by the actual center.

## 9. Full Green tail and a signed finite-return enclosure

Domain restriction for ALL formulas in this section: the guarded Green
construction below estimates Z,L and Fsec in W=A_H^(1/4) with H<H_e<h<H_g.
Its paired enclosures use the fixed old K only IF that map has separately
paid domain W and a bounded W-to-real-core norm. No H_g-only K may receive
this lower-width estimate. Part I-A upgrades the AFFINE residual on its
own fully bounded complex disk; it is not a proved upgrade for these
secant numerator maps. This section asserts no instantiated endpoint-width
secant enclosure without additional actual norm evidence.

This section is conditional on one PAID complex geometry disk |z|<=r and its rotated forward neighborhood, with a strict retained angular width H. It does not infer such a disk from source bounds alone.

Choose h<H_infty and logarithmic-derivative E_h order 12 with the actual norm conversion. Put

    eps(r)=|| (Phi_*-bw)/(bw) ||_(12,h)
                         +r ||v_Phi/(bw)||_(12,h),
    Qmin=Q_*-r|v_Q|, Qmax=Q_*+r|v_Q|.

Keep Qmin>0,Qmax<1, 0<eta<L1<L0, H<H_e<h,
Qmin e^-L0>e^-h, Qmax e^L0<e^h, eps<=eps_bar<1/4 and
2[-log(1-eps_bar)]<L0-L1. The analytic inner radial inverse is obtained by solving

    v0=v+[log A_z(e^v)-log A_z(e^-v)]/2,
    A_z(w)=Phi_z(Q_z w)/(b Q_z w).

Its derivative correction has modulus <=eps_bar/(1-eps_bar)<1/3. The contraction on radius 2[-log(1-eps_bar)] stays in the annulus. Its even/periodic radial graph

    rho_z(J(e^v0))=b Q_z sqrt(A_z(e^v)A_z(e^-v))

descends through BOTH poles. With

    qrad(eps)=(2eps+eps^2)/(1+sqrt(1-2eps-eps^2)),
    B_rho=b(|Q_*-a/b|+r|v_Q|)+b Qmax qrad(eps),
    d_E=dist(E_eta,boundary E_L1),
    Crot=1+2e^eta/d_E+2e^(2eta)/d_E^2,

complex rotations have ||rho_z((R_beta .)_3)-a||_C2<=Crot B_rho. This must lie in the actual old COMPLEX variational inverse neighborhood, including its normal/area branches. Real exterior uniqueness is not a complex inverse bound. If that old neighborhood is paid, no additional CFIE guard is imposed here.

The exact outer identity is

    R_B=b sqrt(A(w)A(w^-1)),
    mu_B=J(w sqrt(A(w)/A(w^-1))), A(w)=Phi_z(w)/(bw).

It gives |R_B|>=b_-:=b(1-eps) and angular growth at most H_e-log(1-eps). Choose

    a+B_rho<A<b(1-eps)^2 exp(eta-H_e),
    nu=eta+log(b/A)-H_e+2log(1-eps)>0,
    Rsrc=2 max{A e^eta,b(1+eps)e^H_e}.                  (9.1)

All inequalities refer to the same disk. Put M_j=M_j(Rsrc+1) from (8.1); the extra unit pays entire-source gradients needed for traces.

For completeness the full tail mechanism is physical. The pulled old variational inverse with norm L_var, a trace lift and its conormal estimate give

    ||w_j||_H1<=C_lift(1+L_var C_form)||Jj|A||_H1/2,
    ||Lambda_A(-Jj|A)||_H^-1/2<=C_con ||Jj|A||_H1/2.

Lambda_A uses reference measure and is j_A partial_nu w on the real slice. The actual complete boundary Green representation gives the degree-l coefficient vector through

 c_lm=i[ integral_S2(-Jj|A) N_A.grad psi_lm dOmega
               -<Lambda_A(-Jj|A),psi_lm composed X_A> ],

where psi_lm=j_l(|x|) conjugate_coeff(Y_lm(x/|x|)); only its fixed polynomial coefficients are conjugated. This retains actual normals, areas and full conormal data. The entire regular radial series and one derivative, paired with the full degree-l addition identities, give a bound

    ||c_l(rotation)||_2<=C_G M_j(l+1)^3 A^l/(2l+1)!!.

Real rotational covariance extends holomorphically to the guarded rotations. The exact addition identity and the Laplace-integral lower bound for P_l(cosh(2eta)) then imply the deliberately enlarged bound

    |c_l|<=C'_G M_j(l+1)^4(Ae^-eta)^l/(2l+1)!!.        (9.2)

These are all degrees, including l=0, not an analytic output assumed from arbitrary L2 forcing. Constants refer to the fixed actual inverse, chart and source compact. The Hankel series on the compact nonzero R_B gives a single C_H for all degrees. Combining (9.1),(9.2) yields

    S_nu=sum_(l>=0)(l+1)^4 e^(-nu l)/sqrt(4pi(2l+1)),
    C_emb=sqrt(4pi)*2/(1-e^-H_e)
                  *[sum_(l>=0)(l+1)^(1/2)e^(-2(H_e-H)l)]^(1/2),
    B_j=C_emb[1+(C'_G C_H/b_-)S_nu]M_j.               (9.3)

The factorial ratio is exactly 1/(2l+1); poles and degree zero are retained. Subtracting the full Chebyshev tail before each zonal pairing proves the displayed embedding factor. Hence ||Z||_W<=B_0 and ||L||_W<=B_1 on the disk, and these response maps are holomorphic into that full W. Equality with the physical exterior field follows first at large radius and then by unique continuation on its own exterior.

Here is the bounded integration for the SAME corrected secant. For 0<=z<=S<r, Cauchy and the integral in section 7 give

    ||E_ret(z)||<=||G^-1K||[
                         B_0/(r-S)^3+B_1/(r-S)^2].     (9.4)

The factors are exact: int r(1-r)dr=1/6 cancels the third-derivative 6, and int r dr=1/2 cancels the second-derivative 2. A sharper alternative uses Fsec's double zero. With B_F=B_0+rB_1, its full coefficients satisfy ||f_n||<=B_F/r^n, so

    Fsec=z^2 Qsec+z^3 H3(z),
    ||H3(z)||<=B_F/[r^3(1-|z|/r)],
    E_ret(z)=G^-1K H3(z)                              (9.5)

on the real segment. The bounds apply to the holomorphic trace first; K is only applied as a bounded REAL map on the real segment.

For any real row ell on the actual two-dimensional source space, define

    E_ell(z)=beta z^3 ||ell G^-1K|| B_F/
                                  [t0 r^3(1-z/r)].

The complete source-specific signed enclosure is

    beta z^2 ell V2-E_ell(z)
       <=ell delta lambda_lin(z)
       <=beta z^2 ell V2+E_ell(z).                    (9.6)

It retains the entire physical tail and the signed actual quadratic return. No sign is certified because the actual coefficient/budget comparisons are unpaid. A sufficient source-clearance comparison would be

    beta z^2||V2||+
      beta z^3 ||G^-1K|| B_F/[t0 r^3(1-z/r)] < a_lambda(z), (9.7)

where a_lambda is a proved available correction allowance, not a chosen number. The complete wall corrections from (3.7), flux reserve and nonlinear/chart remainder still have to fit their joint allowances. This inequality is a sufficient trial, not a necessary condition for all continuations.


## 11. Flux, means, once-only center and physical restoration

For the complete real normal reconstruction put g_A=h_A/(Q sqrt(J_Q)), g_B=h_B/sqrt(J_1), with even Laurent coefficients A_n,B_n. Retain

    Qdot=Q(A0-B0), f0=B0,
    f_n=2(B_n-Q^n A_n)/(1-Q^(2n)),
    f_-n=2(Q^n A_n-Q^(2n)B_n)/(1-Q^(2n)), n>=1,
    Xi=w Phi' f.                                      (11.1)

The actual centered barycenter row is Vol(A)^-1 int_A-boundary x3 h_A dS. In uncentered coordinates it is Vol(Ahat)^-1 int(y3-b_ctr)hhat dS. The C110 repair, including quotient and reparametrization terms at second order, governs both means and the gauge; no independent center variable is introduced. Center once by

    U_cen(x)=e^{-i b_ctr}U_unc(x+b_ctr e3).

Both walls and the true source are translated. The coefficient-one original plane is thereby preserved. On real current states the corresponding raw trace is multiplied by e^{-i b_ctr}; its whole norm is unchanged. A fixed real K must be transported as K_cen(g)=K_unc(e^{i b_ctr}g) at that fixed state; parameter derivatives also differentiate the center. All K formulas above are explicitly uncentered.

Let V_F=W_A[J0+zJ1] and Fsec=Tr_B V_F. On the real secant the normalized physical total field is beta V_F, so its normal derivative is beta partial_nu V_F and

    Im int_B conjugate(R_sec) partial_nu(beta V_F)dS
      =beta^2 Im int_B conjugate(Fsec)partial_nu V_F dS=0. (11.2)

The actual physical field e^{i chi}zeta* beta V_F adds the factor |zeta*|^2 to this identity. The sign follows from Green's identity in the actual shell, with zero inner trace and current material-outward B normal. A real constant left after reduction is recovered only when its actual flux coefficient is nonzero with a paid margin. The coefficient involving the raw normal scales by beta, not by the wrong d beta; old spherical reserves cannot be silently reused.

For a finite chart reconstruction Delta=Delta_lin+r_chart the full remainder retains R_x r_chart in addition to the Hessian and higher terms. Indeed Taylor expansion at fixed external t gives R(x+Delta)-R(x)-R_x Delta_lin = R_x r_chart + integral_0^1 (1-theta) R_xx(x+theta Delta)[Delta,Delta] dtheta, for Delta=Delta_lin+r_chart, on its actual C2 domain. No source normalization or signed pairing removes that term, nor the off-zero phase/normal/area transport.



# Part III. Real/complex physical source costs and flux

## 3. Real physical source bounds, repaired coefficients

Direct differentiation shows

 0<beta<=1,
 (beta z)'=[eps+(t0^2+a_path t0 z)/q]/(eps+q)^2>0,
 0<=beta z<1/D.                                    (R8)

The second inequality beta<=1 uses eps+q>=eps+t0=1. The limit in R8 is
1/D, not eps/D. All these statements concern the corrected beta.

For the actual source templates define A0=|H0(a_seed)|, A3=|H3(a_seed)|.
For a complex spatial ball B_R^C and the maximum norm over individual fixed
Cartesian derivatives through order k, the entire solid-wave formula is

 j_l(r)P_l(x3/r)=(4pi i^l)^-1 int_S2 exp(i x.omega)P_l(omega3)dOmega.

It follows first from the exact plane expansion on real x and then from
entire continuation. Since |P_l|<=1 on the real sphere and every derivative
introduces factors of omega of modulus<=1, the respective template norms
are at most A0 exp(R), A3 exp(R), exp(R). No mode of the plane or scattered
field has been truncated. A sum norm adds its stated multi-index count.

Consequently for ALL real z>=0,

 ||I(z)||_(C^k(B_R^C))
 <=exp(R)[eps A0+(eps|zeta_star|+eps|U|/D)A3+1].     (R9)

The old coefficient eps^2|U|/D was wrong. With
Bm=|t-t0|+2(1-t)|sin(phi/2)|, the exact finite variation upper test is

 ||I(z)-I(0)||<=exp(R)[Bm(A0+|zeta_star|A3)
                         +eps beta z |U|A3+|t-t0|]. (R10)

This follows by comparing the monopole coefficients (1-t)exp(i phi) and eps,
then retaining the additional eps beta z U coefficient of h. It is not
claimed small until evaluated against an actual source compact. Source
coordinate clearances |Uz|<d_u and |phi|<d_chi remain separate conditions.

The physical real source rate is also explicit. q'<=D, t'<=eps D,
|beta'|<=D, |phi'|<=|C|, and 0<(beta z)'<=beta<=1. For
A=beta exp(i phi), B=beta z exp(i phi), this gives
|A'|<=D+|C| and |B'|<=1+|C|/D. Since
I=eps exp(i chi_star)[A(m+zeta_star h)+B U h]+t p,

 ||I'(z)||<=exp(R){eps(D+|C|)(A0+|zeta_star|A3)
                 +eps|U|(1+|C|/D)A3+eps D}.         (R11)

The old rate bounds used beta'=-t', which was false: the correct relation
is t'=-eps beta'. R11 makes that cost explicit.

## 4. Complete complex source tube and C=0 exception

Suppose C!=0. The zeros -t0/(a_path+/-i t0 C) of w_+/w_- are distinct
and simple, a distance t0/D from the nonnegative real axis. Fix 0<theta<1
and rho=theta t0/D. On the simply connected tube dist(z,[0,Zend])<rho,
choose q=sqrt(w_+ w_-) with q(0)=t0. For a real r>=0 within rho of z,
the relative perturbation of each w factor has modulus<theta. Thus

 Re q(z)>=c_theta q(r)>0,
 c_theta=(1-theta)sqrt(1-theta^2),
 |exp(+/-i phi)|<=c_phi=sqrt((1+theta)/(1-theta)),
 |t|<=c_t=1/sqrt(1-theta^2).                         (R12)

This uses the argument bound arcsin(theta) on each factor and the branch
continuous from positive real q. It proves eps+q!=0. The CORRECT beta bounds
are

 |beta|<=B_beta=1/(eps+c_theta t0),
 |beta z|<=B_z=max(rho/eps,1/(c_theta D)).            (R13)

For the second, q(r)>=D r and |z|<=r+rho give
(r+rho)/(eps+c_theta D r); its maximum on r>=0 is the maximum of its
endpoint values. In particular |beta|<=1 on the COMPLEX tube is not asserted.

The complete complex physical source is therefore bounded by

 ||I(z)||_(C^k(B_R^C))
 <=exp(R){eps c_phi B_beta(A0+|zeta_star|A3)
                          +eps c_phi|U|B_z A3+c_t}. (R14)

This is a real finite-source path with an explicitly bounded holomorphic
continuation, not independent complex physical control. It pays only the
source input of C095 an:source; its rotated-geometry inverse premises remain.

If C=0, take q=t0+a_path z, phi=0. Then
beta=1/(1+a_path z), t=(t0+a_path z)/(1+a_path z).
The radicand zero -t0/a_path is REMOVABLE; the remaining possible pole is
-eps. On an open tube of radius 0<rho<=eps/2 about [0,Zend],

 |beta|<=2, |beta z|<=eps, |t|<=1+2eps,
 ||I(z)||<=exp(R)[2eps A0
              +(2eps|zeta_star|+eps^2|U|)A3+1+2eps]. (R15)

The beta-z bound follows by maximizing (r+rho)/(1+a_path r-a_path rho),
whose endpoint values are <=eps and eps. This proof includes U=0.

For C!=0, each radicand zero is simple. The high-degree physical source
component is exactly t(z)p_(>=4), so no m/h/degree1,2 controls can remove
the branch of t there. This does not assert that every particular resulting
wall residual has a nonremovable singularity. For C=0 there is no such branch.


## 6. Physical input restoration, constant flux and center

The raw residual in this packet retains its displayed fixed denominator and
the actual beta=1/(eps+q). All derivatives must be computed from that complete
incident and the changing actual fields. No separate finite input-identification
or unspecified M1 correction theorem is asserted here. The finite chart
reconstruction keeps R_x r_chart as stated and derived in Part II section11;
the source and flux identities below do not pay its nonlinear size.
Write Fphys=exp(-i chi)Tr_B U_A[I]=zeta_star R and
btilde=exp(-i chi)partial_nuB U_A[I]. Shell Green identity is exactly
int_B Im(conj(Fphys)btilde)dS=0, with CURRENT area and material normal.
For raw R=(zeta/zeta_star)k+E, real k, the actual reserve
Omega=int_B Im(conj(zeta)btilde)dS gives

 |k|<=||btilde||_L1 |zeta_star| ||E||_C0/|Omega|.     (R18)

If instead the numerator Z+zL is temporarily used, its omitted line is
zeta/(zeta_star beta), not zeta/zeta_star. In the exact identity Rsec=beta M_xi(J0+zJ1), both the physical trace and
normal contain zeta_star beta; the actual flux is not protected by dividing
that scalar away. The C112 integrated flux-rate formula must still be paid
using actual W, normals and area. R11 only bounds W's incident component;
the inner shape datum and whole outgoing response remain.

Finally recover b_ctr from the actual inner volume moment, translate BOTH
walls/source/field by -b_ctr e3, and multiply by exp(-i b_ctr) once. This
preserves p exactly. No source-center control is added. The C110 quotient,
normal/area and tangential acceleration formulas remain unchanged. On a
complex centered spatial compact enlarge its radius and bound that phase
using the actual center map; the uncentered source estimates alone do not
pay that complex displacement.



# Endpoint scope

As real z tends to infinity beta*z tends to1/D and (1-t)*u tends to eps*U/D. The phase tends to chi_star+arg(a_path+i*t0*C). For U nonzero the entire h wave remains; U=0 is not excluded. This is a statement about the explicit source, not legality or matching of an endpoint. No new zero or current-region inverse is concluded.
