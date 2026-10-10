# C001 — fixed-output projection pays the current-wall correction

AUTHOR_RESEARCH, not a cold review or service verdict. RH_MODE=RETHLAS_ONLY. Requested role settings gpt-6-astra / ultra, fork_context=false; backend identity UNKNOWN. No descendants or external/service calls. Family SHA256: 500d276383560727d92a3054051081084eddebe8529a1b254d09fee9a47c4009.

## Statement and exact hypotheses

Use the SAME frozen dimensionless a, b, four real signed modes, and Z=|z|_1<=4/a. In particular a>=100000. Let V=U_0+u_1+...+u_4 be the complete comparison fields defined in the old P2 module, and b_g=V|Gamma_g. Let e be the ACTUAL outgoing solution on the entire CURRENT exterior with Dirichlet data -b_g. Keep the old explicit C_* exactly, with no enlarged a.

From the complete source/collar/current-wall argument in P2 one has

    ||b_g||_L2(Gamma)+||grad_Gamma b_g||_L2(Gamma) <= 3a C_* Z^5,
    ||partial_nu e||_L2(Gamma) <= 72a C_* Z^5,
    area(Gamma)<=16pi a^2.

For the FF4 normalized Legendre coefficient A_l(e)=F_l(e)/(4pi) in these dimensionless coordinates, the sharpened estimate is

    |A_l(e)| <= 100(2l+1) a C_* Z^5,  l=0,1,2.       (C1)

Consequently, for the actual correction to K=H2+5H1+10H0,

    |K(e)| <= 3000 a C_* Z^5 <= 3072000 C_*/a^4.      (C2)

This improves only the fixed-output remainder; it makes no improved claim about the full farfield norm.

## Exact all-mode Green projection

For a zonal outgoing field e, the COMPLETE Green formula for FF4 is, with a global sign depending on the orientation convention,

    F_e(hat x)= integral_Gamma [ e(y) partial_nu exp(-i hat x.y)
                                - exp(-i hat x.y) partial_nu e(y)] dS_y.

The possible common sign will not affect any estimate below. Both terms are kept. Project the observation variable onto degree l BEFORE estimating the integral. The plane-wave addition theorem, or its direct Legendre integration, gives the exact identity

    (2l+1)/(4pi) integral_S2 exp(-i hat x.y) P_l(hat x.d) dS_hatx
       = (2l+1)(-i)^l j_l(r) P_l(mu),

where r=|y| and mu=y.d/r. Smoothness allows the actual material normal derivative to pass through this angular integral. Thus, writing psi_l(y)=j_l(r)P_l(mu),

    A_l(e) = +/- (2l+1)(-i)^l/(4pi)
                  integral_Gamma [e partial_nu psi_l - psi_l partial_nu e] dS. (C3)

No source or PDE mode was removed. The actual e retains its full infinite outgoing expansion. Formula (C3) is a scalar functional of that complete response.

## Uniform fixed-l kernel bounds, including true normals and poles

The exact elementary functions are

    j0(r)=sin(r)/r,
    j1(r)=sin(r)/r^2-cos(r)/r,
    j2(r)=(3/r^3-1/r)sin(r)-3cos(r)/r^2.

On every current wall r in [a-1/8,a+1/8], a>=100, these imply

    |j_l(r)| <= 2/a,    |j_l'(r)| <= 2/a, l<=2.

For example the largest derivative majorant is

    |j2'| <= 1/r+4/r^2+9/r^3+9/r^4 < 2/a.

The other two derivative bounds are smaller. Also |P_l|<=1 and
|grad_S P_l|<=l(l+1)/2<=3, valid at both smooth poles. Therefore, with nu the TRUE unit normal of the current graph,

    |partial_nu psi_l| <= |grad psi_l|
       <= |j_l'| + |j_l| |grad_S P_l|/r <= 3/a.        (C4)

This uses the full ambient gradient, so graph slopes and both normal components are included without a radial-normal substitution.

## Constants and finite frozen-a payment

Apply Cauchy–Schwarz in (C3), area^(1/2)<=4sqrt(pi)a, (C4), and the complete trace bounds:

    |A_l(e)| <= (2l+1)/(4pi) * 4sqrt(pi)a
                    * [(3/a)(3a)+(2/a)(72a)] C_*Z^5
              = (2l+1) 153/sqrt(pi) a C_*Z^5
              < 100(2l+1) a C_*Z^5.

The sum of coefficient weights for K is 5+5*3+10*1=30, proving (C2).

The immutable freeze has a=pi(ceil(T)+1), T>=8M and M>=1024000 C_*.
Thus a>8192000 pi C_*, and the fourth-order current-wall contribution satisfies

    a^3 |K(e)| < 3072000/(8192000pi) = 3/(8pi).       (C5)

This is an ACTUAL finite bound at the frozen a, not an a->infinity assertion. No new threshold is required. For H2 alone the corresponding bound is a^3|A2(e)|<1/(16pi), since 500*1024/(8192000pi)=1/(16pi).

## Dependencies and first remaining arrow

The retained boundary defect and normal-trace constants depend on the old P2 full source norm, bilateral collar, variable-radius trace, Taylor recursion, and P4 current outgoing estimate. The original plane remains coefficient one; V+e is the actual field by boundary closure and outgoing uniqueness. The pullback mass clarification is the single determinant if continuity is used.

The result is a complete improved CORRECTION estimate, not a Pi2 feasibility or exclusion theorem. The first remaining arrow for using it as a separator is an explicit nonzero correlated polynomial main term with all lower Taylor fields paid on the entire Z1 enclosure. Those finite Taylor contributions are NOT included in (C2), which concerns only e.

## Reproduction

Read complete old P2 sections5–6 and P4 section1; substitute their exact current-wall trace bounds in (C3). Differentiate the three printed j_l expressions and use a>=100. The constants require only the exact arithmetic 3*3+2*72=153, 5+15+10=30, 4^5=1024 and the frozen threshold. No numerical solve, scan, additional shape parameter or external result is used.
