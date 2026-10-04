# Actual normal and source upper bounds from spare geometric width

AUTHOR_RESEARCH. This is a conditional downstream lemma for the lead's farther-real-fluid theorem, with the actual entire C105 source retained. It is not a stronger all-data input theorem at polynomial order p+4, a new zero state, or a real inverse bound. Here p=1/4, D=log(1/Q), tau_A=sigma, tau_B=H=sigma+D.

## Hypotheses and exact width payment

Use the complete geometric/physical assumptions of lead CRITICAL_COLLAR_DRAFT002, including regular complex J^-1/2 for the NORMAL factors. In addition to its ordinary exterior-A bound F_phys,A, the DtN estimate at B uses the separate ordinary exterior-B bound F_phys,B from H-forward BACKWARD_VOLTERRA_INVERSE_007. A theorem about a whole intermediate family B(s) would need its corresponding ordinary family bounds; only these two walls are used below.

Choose rho>0 with

    4rho < min(eta, b-H-2delta).                            (U1)

The wider input sigma+4rho and output H+4rho then fit the SAME farther real level b and delta. Use a positive residual annular margin eta'<eta-4rho. Thus no new longer real level is invented. The analytic M,J, their derivatives, W, curvature and all required reciprocal gauge branches must remain bounded on this paid domain. Their bounds are geometric inputs, not source-core assumptions. At the fixed C105 S0 this use remains subject to the fixed-state clarification appended to file005; (U1) does not silently alter original sigma or delta.

Let C_lens,A(tau) be the actual lens constant at inner width tau. Let c_i(tau_i') bound the actual remainder

    C_i=B_gauged,i+(N+1/2): A_tau_i'^p -> A_tau_i'^p.        (U2)

These c_i are supplied by the differentiated reference representation and the corresponding F_phys,i, not assumed complex inverse bounds. All norms below may depend on k,Q, the declared margins, geometric multiplier norms, F_phys,A and F_phys,B, and the stated entire source. No uniformity on an unknown family is asserted.

## Entire source and actual outgoing boundary data

Put I=epsilon q_z+t p, with precisely the C105 q_z, fixed p and c_sec=0. Let w=P_A[-I_A] and U=I+w. The meridian traces of I and its first spatial derivatives are holomorphic at BOTH poles: every entire axisymmetric Helmholtz function expands in z and x1^2+x2^2, which become Z_r and r^2(1-mu^2)M_r^2. Their normally convergent series on the compact complex image give full trace bounds. This argument includes the plane's complete tail; it does not replace it by a density in L2.

Define the actual gauged boundary data

    y_A=-Q^(1/2)M_Q^(1/2) I_A,
    y_B=M_1^(1/2) E(-I_A).

For any paid width sigma'>sigma,

    Y_A=||y_A||_A_sigma'^p,
    ||y_B||_A_(sigma'+D)^p <= C_lens,A(sigma') Y_A.         (U3)

Both are traces of the SAME outgoing w. Its restriction outside B is the actual outgoing exterior-B solution with datum y_B, so (U2) at B applies without evaluating a B-field in its material.

## One derivative lost, then paid by width

For an integer m>=0 set

    S_m(rho)=sup_(l>=0) (l+1)^m exp(-rho l).

For m>0, S_m(rho)<=exp(rho)m!rho^-m follows from the m-th term of the exponential series; S_0=1. Therefore the exact coefficient inequality is

    ||f||_A_tau^(p+m) <= S_m(rho)||f||_A_(tau+rho)^p.        (U4)

Let alpha_i=1/2+M_s/(2M) at the corresponding wall, r_A=Q,r_B=1. The true physical normal is

    partial_nu_i w = r_i^(-3/2)J_i^(-1/2)M_i^(-1/2)
                    [- (N+1/2)y_i+C_i y_i-alpha_i y_i].   (U5)

This formula retains the actual material-outward normal; physical area is r_i^2 M_i sqrt(J_i)dOmega. There is no spurious second curvature condition at a pole.

Let G_i be the multiplication norm of J_i^(-1/2)M_i^(-1/2) on A_tau_i^(p+3), and let a_i^mult be that of alpha_i on A_(tau_i+rho)^p. By (U2), (U4), and (l+1/2)<=l+1,

    ||partial_nu_i U||_A_tau_i^(p+3)
      <= ||partial_nu_i I||_A_tau_i^(p+3)
       +r_i^(-3/2) G_i
          [S_4(rho)+(c_i(tau_i+rho)+a_i^mult)S_3(rho)]
                            ||y_i||_A_(tau_i+rho)^p.       (U6)

Thus the actual normal factor is bounded at polynomial order p+3=13/4 at the BASE width. The input field needs only order p at a PAID larger width. This is exactly where the one-order loss of B(s) is accounted for; a putative p+4 all-data estimate at unchanged input width is neither asserted nor needed. Entire I supplies the first term directly. Apply (U3) at sigma+rho for the second wall.

To see that these normal bounds give the needed actual multiplication operators, write f=sum f_j^Y Y_j and f=sum f_j^P P_j, so f_j^P=sqrt((2j+1)/(4pi))f_j^Y. The bandwidth/Schur argument gives the sufficient all-degree multiplier bound

    ||M_f||_(A_tau^p->A_tau^p)
      <= sum_j |f_j^P|(2j+1)(j+1)^p exp(tau j).

Cauchy-Schwarz against ||f||_A_tau^(p+3) bounds the sum by a finite universal factor: its remaining squared weights are (2j+1)^3/[4pi(j+1)^6], a convergent series. Therefore (U6) discharges the normal UPPER multiplier factors in the ordered operator at base widths. Reflected factors obey the same bound. The physical factors M and J have their own geometric estimates.

## Whole actual source, quadratic source and their limits

For any legal entire first source

    f1=t_dot(p-q_z)+epsilon(q_z,u u_dot+i q_z chi_dot+z_dot Dq_z),

the mismatch remains Mf1=f1_B-E f1_A. Formula (U3), the true gauges and the entire-source compact-image bounds give its full A_H^p upper bound and its normalized A_sigma^p bound. Applying the explicit pure-transfer inverse, when used, gives exactly E^-1 Mf1=E^-1 f1_B-f1_A and the upper bound in file006. This is an estimate for the actual source, including every coefficient, not a freely selected right-hand side.

For the quadratic source one must supply a COMPLETE compatible first field W=f1+P_A[-f1_A-partial_nu_A U h_A], with real velocities at the two appropriate wider widths. This is a regularity premise on a proposed tangent, not a claim that a new compatible tangent exists. The four-rho reserve in (U1) permits the following explicit nesting of uses: bound U's normal multipliers at tau_i+2rho from U at tau_i+3rho; multiply by h_i at tau_i+2rho; propagate W from sigma+2rho to H+2rho; bound its normals at tau_i+rho; absorb the remaining polynomial product costs at tau_i. Inputs h_i at tau_i+3rho suffice for all these estimates by (U4). Geometry and entire source traces are available up to tau_i+4rho.

The complete terms are precisely

    R_i=2h_i partial_nu_i W-H_i h_i^2 partial_nu_i U,
    R2=R_B-E R_A.                                        (U7)

Curvature H_i has its true geometric value. The stated products, (U6) and (U3) show that R_A is in A_sigma^p and R_B,R2 are in A_H^p, with a bound quadratic in the declared first-velocity and source-rate norms. A bound for the full second source also retains f_quad in file003(N4); its fixed entire q derivatives give the corresponding quadratic source-rate bound. No term E R_A, real normal factor, flux relation, barycenter contribution or Q-dot mean is removed.

This domain result was ALREADY present in C037 section5 under its different width certificate. The potential C109 change is the geometric route to the forward constants and their explicit Volterra inverse dependence, not the formulas, domain membership or a real correction to R2.

Finally an upper bound for a=exp(-i chi)partial_nu_A U or b=exp(-i chi)partial_nu_B U does not prove that b_R has a nonzero complex margin. It also does not separate

    a_I(mu_sigma)-m(mu_H)a_R(mu_sigma)

or control the complete real kernel/core response. No lower bound follows by taking reciprocals of (U6). The old C105 arc already supplies these relevant old-chart facts in its own scope; no newly enlarged zero-control region is obtained here.

## Proof status and reproduction

Conditional lemma, AUTHOR_RESEARCH only. Dependencies read fully: lead draft002; H-forward 002,003,005,006,007; C095 gauge/analytic/inverse appendices; C037 complete170-line proof. H-forward004 is used only through its exact endpoint formula already given in003 and the complete version in007; no unread extra assertion is imported. Reproduce (U4) coefficientwise, derive (U5) by differentiating w=r^-1/2 M^-1/2y, and apply the displayed ordered inequalities. No floating calculation or additional model role is involved.

First terminal open arrow after these forward/upper-domain estimates: obtain a source-controlled REAL solution of the full ordered equation and its nonlinear loads on a genuinely enlarged legal region, retaining all kernel dimensions. This file supplies upper factors for that task; it does not assume the missing phase/core lower control.

Consolidation read-scope update: H-forward GAUGED_DTN_DERIVATION_004 has subsequently been read in FULL as well. Its D5/D6 match the endpoint estimates used here. This is an author dependency check, not an independent review or acceptance.
