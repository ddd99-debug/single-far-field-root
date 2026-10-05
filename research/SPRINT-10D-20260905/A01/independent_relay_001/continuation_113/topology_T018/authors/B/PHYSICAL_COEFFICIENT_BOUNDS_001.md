# Actual source coefficients, ordered full operators, and the old coverage test

AUTHOR_RESEARCH, C113 B. Same U(rho), S*=S(t0), t0=tau/4 and original t; no new inverse or exact state is assumed. k=1 is solely the shared normalization. All derivations are uncentered first; the exact common barycenter translation and phase are composed once. This document supplements FIRST_NONAUTOMATIC_TEST, not a service submission.

## 1. Exact coefficient norm rather than an unspecified source Lipschitz constant

Put J_l=j_l(r)P_l(mu), psi_l=(2l+1)!! J_l, and define fixed entire inputs

    m=-i H0(a)J0, h=-i H3(a)J3,
    r_j=gamma J_j/(alpha v Delta_j),
    Delta_j=j_j(b)-E_j j_j(a), v=1/10.

Thus q0=e^(i chi)(m+zeta h), Q_j=e^(i chi)zeta r_j. Define their psi coefficients

    m0=-iH0(a), h3=-iH3(a)/105,
    r1=gamma/(3 alpha v Delta1), r2=gamma/(15 alpha v Delta2),
    P_l=i^l/(2l-1)!!, (-1)!!=1.

In this paragraph r1,r2 denote SCALARS, distinguished from the italic entire r_j above by context. No response is truncated: only these prescribed regular INPUTS have finite degree. The exact plane has all coefficients P_l.

For the actual phase diagnostic Ibar=e^(-i chi)I define

    x=1-t, w=t e^(-i chi),
    a0=x, a3=x zeta, a1=zeta c1, a2=zeta c2, ap=w.

For two arbitrary real source/control points at the SAME or different geometry, the entire uncentered inputs obey the following exact X_L difference identity. Geometry is absent from the input identity:

    ||Ibar-Ibar*||_L
      = |m0 Delta a0+Delta ap|
       +L |r1 Delta a1+i Delta ap|
       +L^2 |r2 Delta a2-Delta ap/3|
       +L^3 |h3 Delta a3-i Delta ap/15|
       +|Delta ap| sum_(l>=4) L^l/(2l-1)!!.                  (C1)

The last series is complete and convergent (ratio L/(2l+1)); it is not a finite-tail approximation. The identity follows term by term from the weighted l1 definition of X_L and includes cancellations of the prescribed source and plane in degrees0–3. For a physical, rather than diagnostic, difference replace a0,a3,a1,a2 by e^(i chi)x,e^(i chi)x zeta,e^(i chi)zeta c1,e^(i chi)zeta c2 and ap by t. The same identity then computes ||I-I*||_L. It includes every c_j DQ_j under differentiation.

The lead's S1 is a valid triangle bound for this same physical identity. Equation(C1) is a refinement, not an independent new state. Useful explicit upper coefficients are

    ||m||_L=1/a,
    ||h||_L=|H3(a)| L^3/105,
    ||r_j||_L=|gamma/(alpha v Delta_j)| L^j/(2j+1)!!,
    ||p||_L=sum_l L^l/(2l-1)!!<=exp(L).

The actual radial denominators can be bounded without source scans:

    Delta_j=i phi_j(b)/H_j(a),
    phi1(b)=2pi/(a^2 b^2),
    phi2(b)=6pi(ab+3)/(a^3 b^3).

These follow by substituting b-a=2pi in the exact finite Hankel polynomials, also supplied in the fully read C111 collar. They are strictly nonzero; no complex loading freedom is created.

## 2. Whole frozen old input coverage, with no recentering trick

For the unaugmented g=(1-t)q0+t p the EXACT input distance in the original old norm is

    ||g-q0(u,chi)||_L=t A_L(u,chi),
    A_L=|1+i e^(i chi)H0(a)|
       +L^3|-i/15+i e^(i chi)zeta H3(a)/105|
       +sum_(l!=0,3) L^l/(2l-1)!!.                          (C2)

C095 an:local-section covers the WHOLE cylinder u in [2/25,9/100], chi modulo2pi and the full input ball ||g-q0(lambda)||_L<rho0, with its fixed widths and all real controls. C105 III also proves the real correction on its WHOLE small complex state neighborhood, measured by

    eps=||Phi-bw||_(12,H)+|Q-qbar|
                     +||q^+-q0^+||_L+||q^--q0^-||_L<eps0, (C3)

not only on the selected graph. On real points q^-=conjugate q^+, so the last pair equals twice the actual augmented input difference. Formula(C1), now comparing I to q0 at the SAME lambda, evaluates it exactly.

C111's two graph boxes are only part of this frozen coverage. A putative new protected set must be compared with (C2), (C3), the whole retained old geometry/source margins, and the original C105/C111 intervals. Neither tau, rho0, nor eps0 has a supplied numerical value here. No strict enlargement can be deduced merely from t>tau or from a source-coordinate change. The current work has established no such enlargement and does not shrink those old sets.

## 3. Actual five-field response; exact normal coefficients

For EACH lawful candidate inner wall let V_A[f]=f+P_A[-Tr_A f]. Define the five COMPLETE fields V_A[m], V_A[h], V_A[r1], V_A[r2], V_A[p], where r1,r2 here are the entire inputs. At fixed geometry, their phase-normalized total combination is

    e^(-i chi)U=x V_A[m]+x zeta V_A[h]
                          +zeta sum c_j V_A[r_j]+w V_A[p]. (C4)

Let A_f and B_f be their actual material-outward normal traces on A and B, and F_f their B value traces. B lies in the actual A-fluid. Thus a=x A_m+x zeta A_h+zeta sum c_j A_j+w A_p, and the identical formula gives b using B_f and F using F_f. Every field has all angular degrees, complete radiation, and the full outer incident DtN condition. Changing geometry changes all five fields, their pullbacks, and their normals. Partial source differentiation is not total section differentiation.

The literal real projection is R_u f=Re f-(u/v)Im f and S f=Im f/v. An exact useful specialization is

    R_u(zeta f)=-(u^2+v^2)Im f/v.

Consequently the ACTUAL reciprocal coefficient has the finite coefficient law

    b_R=x Re B_m-(xu/v)Im B_m
          -x(u^2+v^2)Im B_h/v
          -(u^2+v^2)sum c_j Im B_j/v
          +(Re w-(u/v)Im w) Re B_p
          +(-Im w-(u/v)Re w) Im B_p.                     (C5)

This is an exact equality of whole analytic functions. There is no assumption that B_m or B_h is real at the current positive anchor. At the exact round seed they are the real functions alpha and beta P3, explaining why their imaginary responses, rather than all of the degree-three normal, control part of the actual u variation.

For fixed geometry, (C5) gives an entirely explicit finite coefficient enclosure in ANY common real/reflected multiplier norm: form the seven scalar coefficient differences in front of Re B_m, Im B_m, Im B_h, Im B_1, Im B_2, Re B_p, Im B_p, multiply their absolute values by the corresponding complete multiplier norms, and add. This retains c-dependent source changes. For moving geometry add the same coefficients times the actual differences of these seven response functions. Those geometry differences require full forward estimates; they are not zero or arbitrary constants chosen to favor the test.

If a paid multiplier algebra gives R*=||(b_R*)^-1|| and d_R=||b_R-b_R*|| with R*d_R<1, its reciprocal obeys

    ||b_R^-1||<=R*/(1-R*d_R),
    ||b_R^-1-(b_R*)^-1||<=R*^2 d_R/(1-R*d_R).            (C6)

This scalar test assumes only the old reciprocal and the actually bounded coefficient difference. The present file does not assert R*d_R<1 throughout U; the t range in U is independent of its small geometric radii.

## 4. Ordered actual shape/source tensors; full finite head and all return terms

For real h the exact projected shape operator is

    A_S h = c0/(2iv b_R) [b# E(a h)-b E#(a# h)],
    c0=v alpha/gamma.                                  (C7)

Here # is coefficient reflection and E# is the reflected WHOLE transfer. Inserting (C4) gives exactly 25 ordered products and their reflected companions, with scalar coefficients conjugate(a_k)a_l (where a_k are x,x zeta,zeta c1,zeta c2,w). These are coefficients of the SAME actual incidence, not independently tunable physical fields. Every product has the form M_(B_k#/b_R) E M_(A_l), with its outer multiplier before E and its inner multiplier after E. No complex scalar is pulled through a real inverse.

The two actual control columns are likewise

    G_j=c0/(2iv b_R)[b# zeta F_j-b conjugate(zeta)F_j#],  (C8)

where F_j=Tr_B V_A[r_j], not the seed P_j. Source derivatives use the complete F_f as in (C4), with all c_j DQ_j.

To compare these operators at fixed coefficient coordinates, retain Hc and sigma(Q)=Hc-log(1/Q) from the shared tube. For each product the EXACT factorization is

    Q^-N M_out E M_in
       =(Q^-N M_out M_1^-1/2 Q^N) K^+
                                   Q^1/2 M_Q^1/2 M_in. (C9)

After W_sigma(Q), the outer multiplier is W_Hc M_(out M_1^-1/2) W_Hc^-1, at the fixed outer width. The inner multiplier uses sigma(Q). The high-row factor, in normalized Y_l coordinates, is

    r_n(Q,u)=Q^2 exp(-3sigma) d_n(u)^-1
                   sqrt((2n+7)/(2n+1))((n+1)/(n+4))^(1/4). (C10)

All finite n are retained; d_n has the old fixed head convention and the true tail dependence on u. The physical rows1,2 stay unchanged. For any analytic scalar f with unnormalized Legendre coefficients f_j, a concrete all-entry multiplier majorant is

    M_(tau,p)(f)=sum_j |f_j|(2j+1)(j+1)^|p| exp(tau j).  (C11)

If only the weight tau changes, finite degree bandwidth proves the difference bound

    ||W_tau M_f W_tau^-1-W_tau* M_f W_tau*^-1||
      <=|tau-tau*| sum_j j|f_j|(2j+1)(j+1)^|p|
                                             exp(max(tau,tau*)j). (C12)

Proof: each coefficient changes by exp((tau-tau*)(i-j))-1 with |i-j|<=degree(f); use the mean-value bound before the complete Schur row/column sum. For varying f, add (C11) for its actual difference. Spare ellipse width pays the j factor. Differentiating Q^-N alone and discarding its accompanying weights would instead introduce an unbounded n factor and is invalid.

The full differences of (C7)–(C10) can now be telescoped, always in their written order. Every term is a difference of an actual scalar coefficient, response multiplier, reciprocal, K^+/K^-, or row factor, multiplied by the other full factors. Restricting the OUTPUT to any finite head gives the corresponding actual head difference. Its columns still run through the WHOLE space: Pi_N Delta A Q_N is retained, not declared small from one-sided output smoothing. The same formulas give both control/source columns and the unchanged low physical rows. Thus this identifies actual full finite-core coefficient data without assuming a new H^-1 or computing a 2x2 substitute for the joint matrix. No favorable finite-head defect has been certified here.

## 5. Normalized u, chi and t: the exact residual terms

At fixed geometry the diagnostic F of (C4) obeys

    F_u=(F-x F_m-w F_p)/zeta,
    partial_u(F/zeta)/t=-[x F_m/t+e^(-i chi)F_p]/zeta^2,
    F_chi=-it e^(-i chi)F_p.                            (C13)

The corresponding b identities hold with B_f. At fixed u put m_b=Sb/b_R and J_b=S-m_b R_u. The exact parameter derivatives of the projected residual are

    partial_chi(J_b F)
      =t[J_b(-i e^(-i chi)F_p)
         -(J_b(-i e^(-i chi)B_p)/b_R)R_u F],
    partial_u(J_b F)
      =J_b F_u+m_b J_b F-(J_b b_u/b_R)R_u F.            (C14)

For the second identity use (R_u)'=-S and
partial_u m_b=J_b b_u/b_R+m_b^2; the two m_b^2 terms then combine. This includes the u-dependent projection, even at nonzero residual. Differentiation of the high row normalizer adds (partial_u N)J_bF as well. In its tail D_n'/D_n has the original explicitly bounded small relative derivative; head derivatives are zero under the old convention. It is a residual term, not an excuse to omit it.

The normalized monopole term is exactly

    F_m/t=-(eta_B/t)sinc(eta_B)/[a(b+eta_B)]
                 +E[(eta_A/t)sinc(eta_A)/[a(a+eta_A)]]. (C15)

Use the ACTUAL source-centered radii. The lead's S2–S3 follow directly from the radial product and agree with this lane's independent product calculation: both eta_i/t costs contain rho_geometry/t0, and both survive. For two times at fixed geometry,

    ((1-t)/t)-((1-t0)/t0)=-(t-t0)/(t t0).             (C16)

There is no t-t0 denominator in d=c/t. On a differentiable completed section at a FULL ZERO only, the old complete response functional gives

    d_u=K_Q^-1 C_S([p+(1-t)q_m/t]/zeta),
    d_chi=K_Q^-1 C_S(ip).

These are inherited full-high-solve identities, not permission to use C_S on an unproved new section. Off-section source partials (C13) do not equal total section partials. The field/source costs need not have the geometry's old factor t. A residual E with parameter correction O(E/t) therefore still has actual source costs O(E/t); any better geometry cost needs its own proven cancellation.

## 6. What has and has not been paid

(C1)–(C5) are concrete finite-coefficient formulas for the actual finite-source law, with all plane modes. (C7)–(C12) identify the complete ordered coefficient objects required by a genuine old-anchor perturbation test. They use no new real inverse. The remaining critical-width forward/normal variation is tested separately in ACTUAL_FORWARD_KERNEL_TEST_002.md. No uniform full joint defect <1, finite feedback certificate, or protected range has been obtained. The dynamic off-zero normal/projection term in FIRST_NONAUTOMATIC_TEST and the lead's P1–P2 remains part of the derivative unless an equivalent fixed-projection chart is actually constructed.

Dependencies and reproduction: shared definition001; C095 central, analytic_foundations an:cfie, an:propagation, an:normal-bounds, an:real-inverse, an:projected-correction, an:conformal-correction, an:complex-Q, an:local-input-bounds, an:iteration; C105 Parts I–V and VII, IX at the scopes recorded separately; C111 STATEMENT/PROOF/COLLAR_LEMMA and repair007; mandatory full C112 A001–A004/B001–B004/C001–C005. Substitute the given finite source coefficients, apply actual complex forward linearity, and then real projection. No public theorem, numerical experiment, root refinement, or service call is used. These identities are author derivations pending the lead's decision, not self-acceptance.

## Append-only domain correction002

All future uses of the shared domain in this file refer to U002: replace the geometry12 annulus by H_g=H_infinity-eta. Hc and sigma(Q) and all physical/source definitions are unchanged. No extension beyond closed H_infinity is a premise. The scalar source identities are independent of this correction; the geometric/critical estimates require the new explicitly paid interior reserve. Full lead SOURCE_AND_PROJECTION_TEST_001 was read: S1–S3 agree at their scoped level with sections1 and5; P3–P4 remains a conditional chart and is not counted as protected range.
