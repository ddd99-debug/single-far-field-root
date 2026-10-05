# Same-source plane cancellation, phase row, and exact width barrier

AUTHOR_RESEARCH. Root steering002 supplied the paired-coefficient identity; the following independently checks it and its possible use. No protected region or norm lower bound follows here.

Let the actual fixed normalized plane response be P=c(p+s), c=exp(-i chi*)/zeta*, s=P_A[-p|A]. At a real axial outer wall, p=exp(i k d.x), nu_d=nu.d and Z_mu=d.partial_mu X_B are REAL. Put sn=partial_nu s and sm=partial_mu s. Then

    bP=c(i k nu_d p+sn), fP_mu=c(i k Z_mu p+sm).

Direct multiplication gives

    Im(conjugate(bP)fP_mu)=|c|^2[
       k Z_mu Re(conjugate(sn)p)-k nu_d Re(conjugate(p)sm)
                                      +Im(conjugate(sn)sm)].       (1)

The missing pure-plane term is k^2 nu_d Z_mu |p|^2, which is real, hence has zero imaginary part. The signs of both cross terms in (1) agree with the actual material normal. Every coefficient comes from the same actual outgoing s; no freely selected radiating load or second incidence was introduced.

The same algebra extends to the actual analytic ellipse only by coefficient reflection: p^#p=1 because Z is real analytic, and Im# g=(g-g^#)/(2i). Pointwise conjugation at a complex coordinate is NOT used. All factors must exist on the paid width. If ||M_f||_# denotes the relevant actual multiplier norm and reflection has the same norm, (1) gives

    ||M_(Im#(bP^# fP_mu))||
       <=|c|^2[k Zmu_# P_# Sn_#+k Nu_# P_# Sm_#+Sn_# Sm_#]. (2)

Here Sn_#,Sm_# are actual scattered-response multiplier norms, not arbitrary constants declared small. Formula (2) removes the pure-plane square majorant. It still needs both actual scattered derivative bounds at the critical output width, all mixed anchor terms and the complete inner response. It does not establish positivity of the signed feedback or a full inverse.

There is an exact companion row identity. In the plane part of JP,

    bP hB-fP_mu w
      =c p i k(nu_d hB-Z_mu w)+c(sn hB-sm w),
    w=D_B hB-D_A hA real on the real meridian.

Multiplication by (c p)^-1 and taking the real row removes the first term. The inner contribution -(c p)^-1 E(aP hA), both scattered terms, every finite source column and all low/gauge rows remain. This is a possible choice of ordered main part, not a cancellation of the whole physical response. Changing this row away from the anchor requires its actual variable-phase derivatives; one cannot freeze it in the nonlinear equation without accounting for them.

## Why ordinary real forward bounds do not finish this test

The C113 real separated Green estimate controls real C0 values/gradients from whole boundary data under star-shaped geometry. It does not give (2) at the critical ellipse. A direct Green integral over a REAL intermediate sphere has complex kernel singularities before that critical width: for spherical radius R between a and b the complex squared distance from X_b to a real point R omega equals b^2+R^2-2bR cos(theta_complex). It can vanish at angular width log(b/R), which is smaller than D=log(b/a). This identifies the failure of a proposed naive real-kernel analytic continuation estimate; the actual field need not be singular there, because cancellations or deformed analytic contours may extend it.

Thus merely using a real separated clearance in that kernel is insufficient for an A_(sigma+D) bound. The actual C109 critical outgoing transfer with all of its paid fluid foliation, reflected coefficients, gauge/pole and forward inverse assumptions is the appropriate input if invoked. Its constants must then be combined with the entire inner trace p|A, extra derivative orders and multiplier margins. This stage has not established a favorable resulting value for (2) in the FULL two-wall norm at ell=1. A subcritical or physical-L2 estimate cannot be silently substituted.

## Main-system scope

Even a small bound in (2) only concerns the ell^2 term in B's normal-annihilating transport row. The ell-linear anchor/plane terms, ordered inner transfer, actual source/core and both infinite return blocks still determine solvability. Hence the cancellation is useful mechanism discrimination, not a new carrying range estimate. It leaves the complete signed actual Jell bound and nonlinear residual absorption open.
