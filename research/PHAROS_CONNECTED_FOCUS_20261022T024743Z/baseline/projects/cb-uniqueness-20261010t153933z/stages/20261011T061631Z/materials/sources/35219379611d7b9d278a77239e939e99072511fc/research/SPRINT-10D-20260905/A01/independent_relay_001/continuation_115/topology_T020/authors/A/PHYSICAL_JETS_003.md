# A003: full physical jets of the common predictor

## Statement, hypotheses and dependencies

This record gives exact identities for the raw residual of the assigned linear predictor, and a direct test of its cubic term. It does not assert a new zero or a useful new interval. Hypotheses: the actual C111 old graph exists in its stated positive-width geometry space; the anchor and its derivatives are taken from that same graph, t0=tau_old/4. All C114 packet002 geometric, orientation and OLD reduction hypotheses used below are retained. On any finite segment considered, the actual embeddings are C3 in the parameter and sufficiently smooth spatially, the full exterior Dirichlet solutions and their fluid-side derivatives exist, and a common output width is proved before a Banach norm is asserted. The common residual is exactly ACTUAL_RESIDUAL_AND_FRAME.md. No changing t denominator is introduced.

Local sources read completely: C111 packet001 STATEMENT/PROOF/COLLAR_LEMMA; C112 OFF_ZERO_FULL_PDE_DERIVATION_002; C114 packet002 STATEMENT/PROOF/DEFINITIONS/DEPENDENCIES and C004/C006/C007; C110 CENTER_FRAME_MATH_REPAIR_007 and ERRATA. Exact paths and hashes are in READ_SCOPE and SOURCE_HASHES. C114 C4.13's incorrect claim that the chart remainder is absorbed is not used; packet002 proof(9) controls that issue.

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

## First open arrow and reproducibility

The unpaid arrow is a useful bound for the complete R3 in (3.9) at the old inverse's strong width, over a specified predictor/correction domain that is demonstrated to add coverage. A004 tests a concrete forward-inverse construction, rather than naming an unspecified O(s^3). A002 proves a particular naive width transfer false. Reproduce this file by differentiating (3.2), the actual inner-zero trace and the outer composition, then the old graph identity; use the exact source columns to obtain (3.12), and Green/divergence identities for (3.14)-(3.18). No numerical field or service request is part of this proof.
